"""The anonymous version count: the function's counting and the no-IP rules of its whole path.

The static checks below are the enforcement for "no IP address is stored": they fail CI when any
part of infra/ could log a request, or when the function reads more of a request than its method
and body. They cover every .tf file in infra/, not only version-count.tf, because a log on the
app.put.gd distribution or a log group for the function could be added anywhere.
"""
import ast
import datetime
import importlib
import json
from pathlib import Path
import re
import sys
import types
import unittest

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / 'api' / 'version_count.py'

if 'boto3' not in sys.modules:
    try:
        importlib.import_module('boto3')
    except ImportError:  # the function's runtime has boto3; CI's Python may not
        sys.modules['boto3'] = types.SimpleNamespace(resource=lambda *a, **k: None)
sys.path.insert(0, str(API.parent))
import version_count  # noqa: E402


def code(text):
    """HCL without # and // comments, so a comment naming a resource doesn't count."""
    return '\n'.join(re.sub(r'\s*(#|//).*$', '', line) for line in text.splitlines())


def block(text, start):
    """The brace-balanced block that starts at the first { after start."""
    i = text.index('{', start)
    depth = 0
    for j in range(i, len(text)):
        depth += {'{': 1, '}': -1}.get(text[j], 0)
        if depth == 0:
            return text[i:j + 1]
    raise ValueError('unbalanced')


class FakeTable:
    def __init__(self):
        self.items = {}

    def update_item(self, Key, UpdateExpression, ExpressionAttributeNames, ExpressionAttributeValues):
        item = self.items.setdefault((Key['pk'], Key['sk']), {'pk': Key['pk'], 'sk': Key['sk']})
        adds = UpdateExpression.split(' SET ')[0][4:].split(', ')
        for add in adds:
            name, value = add.split(' ')
            attribute = ExpressionAttributeNames[name]
            item[attribute] = item.get(attribute, 0) + ExpressionAttributeValues[value]
        item.setdefault('expires', ExpressionAttributeValues[':expires'])

    def query(self, KeyConditionExpression, ExpressionAttributeValues):
        pk = ExpressionAttributeValues[':pk']
        return {'Items': [item for (key, _), item in self.items.items() if key == pk]}


NOW = datetime.datetime(2026, 12, 10, 12, 0, tzinfo=datetime.timezone.utc).timestamp()
FEED = {'stable': {'release': {'version': '26.1201.7501'}}, 'nightly': {'release': {'version': '26.1209.8533-nightly'}}}


def ping(version='26.1209.8533-nightly', **flags):
    body = {'version': version, 'week': False, 'month': False, 'new': False, 'updated': False, 'kept': False, **flags}
    return {'requestContext': {'http': {'method': 'POST'}}, 'body': json.dumps(body), 'isBase64Encoded': False,
            'headers': {'x-forwarded-for': '203.0.113.7'}}


class Counting(unittest.TestCase):
    def setUp(self):
        self.table = FakeTable()
        version_count._table = self.table
        version_count._latest.clear()
        version_count.time.time = lambda: NOW

    def send(self, event, fetch=FEED.__getitem__):
        return version_count.handler(event, None, fetch)['statusCode']

    def test_each_flag_is_its_own_counter(self):
        self.assertEqual(self.send(ping(week=True, month=True, new=True)), 204)
        self.assertEqual(self.send(ping('26.1201.7501', week=True, month=True, kept=True)), 204)
        self.assertEqual(self.send(ping(updated=True)), 204)
        items = self.table.items
        self.assertEqual(items[('D#2026-12-10', '26.1209.8533-nightly')]['active'], 2)
        self.assertEqual(items[('D#2026-12-10', '26.1209.8533-nightly')]['new'], 1)
        self.assertEqual(items[('D#2026-12-10', '26.1209.8533-nightly')]['updated'], 1)
        self.assertEqual(items[('W#2026-W50', 'nightly')], {**items[('W#2026-W50', 'nightly')], 'active': 1, 'new': 1})
        self.assertEqual(items[('M#2026-12', 'stable')]['kept'], 1)
        # Nothing but counters, the key and the expiry is stored.
        for item in items.values():
            self.assertLessEqual(set(item), {'pk', 'sk', 'active', 'new', 'updated', 'kept', 'expires'})

    def test_rejects_anything_else(self):
        bad = ping()
        bad['body'] = json.dumps({**json.loads(bad['body']), 'os': 'linux'})
        self.assertEqual(self.send(bad), 400)
        self.assertEqual(self.send(ping(new=True, week=False, month=True)), 400)
        self.assertEqual(self.send(ping(kept=True)), 400)
        self.assertEqual(self.send(ping('26.1209.8533-dev')), 400)
        self.assertEqual(self.table.items, {})

    def test_only_released_versions(self):
        # Newer than the channel's feed: not (yet) a release; the app tries again within the hour.
        self.assertEqual(self.send(ping('26.1209.8600-nightly')), 422)
        self.assertEqual(self.send(ping('26.1209.8533')), 422)
        # Feed unreadable: the version's date may be at most tomorrow.
        version_count._latest.clear()
        def broken(channel):
            raise OSError('offline')
        self.assertEqual(self.send(ping('26.1211.9000-nightly'), broken), 204)
        self.assertEqual(self.send(ping('26.1212.9000-nightly'), broken), 422)
        self.assertEqual(self.send(ping('26.1340.9000-nightly'), broken), 422)

    def test_summary_shows_completed_periods_only(self):
        self.send(ping(week=True, month=True, new=True))
        answer = version_count.handler({'requestContext': {'http': {'method': 'GET'}}}, None, FEED.__getitem__)
        summary = json.loads(answer['body'])
        self.assertEqual(answer['headers']['cache-control'], 'public, max-age=300')
        self.assertEqual(summary['days'][0]['day'], '2026-12-09')
        self.assertNotIn('2026-12-10', [day['day'] for day in summary['days']])
        self.assertTrue(all(not day['versions'] for day in summary['days']))
        self.assertEqual([week['week'] for week in summary['weeks']], ['2026-W49', '2026-W48'])
        self.assertEqual([month['month'] for month in summary['months']], ['2026-11', '2026-10', '2026-09'])
        self.assertEqual(summary['latest'], {'stable': '26.1201.7501', 'nightly': '26.1209.8533-nightly'})


class NoIpAnywhere(unittest.TestCase):
    """What keeps "no IP address is stored" true. Narrow a rule only with the privacy page."""

    infra = {path.name: code(path.read_text()) for path in sorted((ROOT / 'infra').glob('*.tf'))}

    def test_no_request_logging_on_any_path(self):
        forbidden = {
            'logging_config': 'CloudFront standard logging (legacy)',
            'aws_cloudwatch_log_delivery': 'CloudFront or Lambda logging through CloudWatch log delivery (v2)',
            'aws_cloudfront_realtime_log_config': 'CloudFront real-time logs',
            'realtime_log_config_arn': 'CloudFront real-time logs on a cache behavior',
            'web_acl_id': 'a WAF, which can log requests',
            'aws_wafv2': 'a WAF, which can log requests',
            'aws_cloudwatch_log_group': 'a log group a function could write to',
            'aws_api_gateway': 'API Gateway access logs',
            'aws_apigatewayv2': 'API Gateway access logs',
            'aws_lb': 'load balancer access logs',
            'aws_alb': 'load balancer access logs',
        }
        for name, text in self.infra.items():
            for word, why in forbidden.items():
                self.assertNotIn(word, text, f'{name} adds {why}; the version count promises no IP is stored')

    def test_function_role_cannot_write_logs(self):
        text = self.infra['version-count.tf']
        actions = re.findall(r'"([a-z0-9-]+:[A-Za-z*]+)"', block(text, text.index('data "aws_iam_policy_document" "version_count"')))
        self.assertEqual(sorted(actions), ['dynamodb:Query', 'dynamodb:UpdateItem'])
        for name, text in self.infra.items():
            self.assertNotIn('"logs:', text, name)
            self.assertNotIn('AWSLambdaBasicExecutionRole', text, name)
            self.assertNotIn('aws_iam_role_policy_attachment" "version_count', text, name)

    def test_nothing_from_the_viewer_reaches_the_function(self):
        cloudfront = self.infra['cloudfront.tf']
        behavior = block(cloudfront, cloudfront.index('"/api/v1/*"') - 60)
        self.assertNotIn('origin_request_policy_id', behavior)
        self.assertNotIn('function_association', behavior)
        self.assertIn('aws_cloudfront_cache_policy.version_count.id', behavior)
        policy = self.infra['version-count.tf']
        policy = block(policy, policy.index('resource "aws_cloudfront_cache_policy" "version_count"'))
        for kind in ('cookie_behavior', 'header_behavior', 'query_string_behavior'):
            self.assertRegex(policy, kind + r'\s*=\s*"none"')
        self.assertRegex(self.infra['version-count.tf'], r'authorization_type\s*=\s*"AWS_IAM"')

    def test_function_reads_only_method_and_body(self):
        source = API.read_text()
        for word in ('print(', 'import logging', 'logging.', 'sys.stderr', 'traceback', 'sourceIp', 'userAgent', 'x-forwarded-for'):
            self.assertNotIn(word, source.split('"""', 2)[2], word)
        def root(node):
            while isinstance(node, (ast.Subscript, ast.Call, ast.Attribute)):
                node = node.value if not isinstance(node, ast.Call) else node.func
            return node.id if isinstance(node, ast.Name) else None
        read_from_event = set()
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.Subscript) and root(node) == 'event' and isinstance(node.slice, ast.Constant):
                read_from_event.add(node.slice.value)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and root(node.func) == 'event':
                read_from_event.add(node.args[0].value if node.args and isinstance(node.args[0], ast.Constant) else node.func.attr)
            # The event is never handed on whole.
            if isinstance(node, ast.Call):
                for argument in node.args:
                    self.assertFalse(isinstance(argument, ast.Name) and argument.id == 'event', 'the event is passed on whole')
        self.assertEqual(read_from_event, {'requestContext', 'http', 'method', 'body', 'isBase64Encoded'})


if __name__ == '__main__':
    unittest.main()
