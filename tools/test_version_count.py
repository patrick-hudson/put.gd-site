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
import subprocess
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

    fail_on = None  # a pk prefix whose update makes the whole transaction fail

    def transact_write_items(self, TransactItems):
        updates = [entry['Update'] for entry in TransactItems]
        assert all(update['TableName'] == version_count.TABLE for update in updates)
        if self.fail_on and any(update['Key']['pk']['S'].startswith(self.fail_on) for update in updates):
            raise RuntimeError('TransactionCanceledException')
        for update in updates:
            pk, sk = update['Key']['pk']['S'], update['Key']['sk']['S']
            item = self.items.setdefault((pk, sk), {'pk': pk, 'sk': sk})
            for add in update['UpdateExpression'].split(' SET ')[0][4:].split(', '):
                name, value = add.split(' ')
                attribute = update['ExpressionAttributeNames'][name]
                item[attribute] = item.get(attribute, 0) + int(update['ExpressionAttributeValues'][value]['N'])
            item.setdefault('expires', int(update['ExpressionAttributeValues'][':expires']['N']))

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
        version_count._client = self.table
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
        # A feed that later fails keeps the last version read as the ceiling.
        def broken(channel):
            raise OSError('offline')
        version_count.time.time = lambda: NOW + 3600
        self.assertEqual(self.send(ping('26.1211.99999999-nightly'), broken), 422)
        self.assertEqual(self.send(ping(), broken), 204)
        # Never read: 503, so the app tries again within the hour.
        version_count._latest.clear()
        self.assertEqual(self.send(ping(), broken), 503)
        self.assertEqual(self.send(ping('26.1340.9000-nightly'), broken), 422)

    def test_a_failed_write_counts_nothing(self):
        self.table.fail_on = 'W#'
        self.assertEqual(self.send(ping(week=True, month=True)), 500)
        self.assertEqual(self.table.items, {})
        self.table.fail_on = None
        self.assertEqual(self.send(ping(week=True, month=True)), 204)
        self.assertEqual({key: item['active'] for key, item in self.table.items.items()},
                         {('D#2026-12-10', '26.1209.8533-nightly'): 1, ('W#2026-W50', 'nightly'): 1, ('M#2026-12', 'nightly'): 1})

    def test_summary_includes_in_progress_periods(self):
        self.send(ping(week=True, month=True, new=True))
        answer = version_count.handler({'requestContext': {'http': {'method': 'GET'}}}, None, FEED.__getitem__)
        summary = json.loads(answer['body'])
        self.assertEqual(answer['headers']['cache-control'], 'public, max-age=900')
        self.assertEqual([day['day'] for day in summary['days']],
                         ['2026-12-10', '2026-12-09', '2026-12-08', '2026-12-07',
                          '2026-12-06', '2026-12-05', '2026-12-04', '2026-12-03'])
        self.assertTrue(summary['days'][0]['inProgress'])
        self.assertTrue(all(day['inProgress'] is False for day in summary['days'][1:]))
        self.assertEqual(summary['days'][0]['versions'], {'26.1209.8533-nightly': {'active': 1, 'new': 1}})
        self.assertTrue(all(not day['versions'] for day in summary['days'][1:]))
        self.assertEqual([week['week'] for week in summary['weeks']], ['2026-W50', '2026-W49', '2026-W48'])
        self.assertEqual([week['inProgress'] for week in summary['weeks']], [True, False, False])
        self.assertEqual(summary['weeks'][0]['channels'], {'nightly': {'active': 1, 'new': 1}})
        self.assertEqual([month['month'] for month in summary['months']], ['2026-12', '2026-11', '2026-10', '2026-09'])
        self.assertEqual([month['inProgress'] for month in summary['months']], [True, False, False, False])
        self.assertEqual(summary['months'][0]['channels'], {'nightly': {'active': 1, 'new': 1}})
        self.assertEqual(summary['latest'], {'stable': '26.1201.7501', 'nightly': '26.1209.8533-nightly'})

    def test_rows_filters_zero_and_nonpositive_counts(self):
        self.table.items[('D#2026-12-10', '26.1209.8533-nightly')] = {
            'pk': 'D#2026-12-10', 'sk': '26.1209.8533-nightly', 'active': 0,
        }
        self.table.items[('D#2026-12-10', '26.1201.7501')] = {
            'pk': 'D#2026-12-10', 'sk': '26.1201.7501', 'active': 2, 'new': 0, 'updated': -1,
        }
        self.table.items[('W#2026-W50', 'nightly')] = {
            'pk': 'W#2026-W50', 'sk': 'nightly', 'active': 0, 'new': 0,
        }
        self.table.items[('M#2026-12', 'stable')] = {
            'pk': 'M#2026-12', 'sk': 'stable', 'active': -1,
        }
        summary = version_count.summary(NOW, FEED.__getitem__)
        self.assertEqual(summary['days'][0]['versions'], {'26.1201.7501': {'active': 2}})
        self.assertEqual(summary['weeks'][0]['channels'], {})
        self.assertEqual(summary['months'][0]['channels'], {})

    def test_post_reply_is_never_cached(self):
        answer = version_count.handler(ping(), None, FEED.__getitem__)
        self.assertEqual(answer['statusCode'], 204)
        self.assertEqual(answer['headers']['cache-control'], 'no-store')

    def test_versions_page_script(self):
        run = subprocess.run(['node', '--test', str(ROOT / 'tools' / 'versions.test.js')],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


FORBIDDEN = {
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
    '"logs:': 'a CloudWatch Logs permission',
    'CloudWatchLogs': 'a CloudWatch Logs managed policy',
    'AWSLambdaBasicExecutionRole': 'the managed policy that lets a function write logs',
}
# The only resources that may name the function's role: its one inline policy and the function.
ROLE_USERS = {('aws_iam_role_policy', 'version_count'), ('aws_lambda_function', 'version_count')}
# The only reads allowed from the event: whole paths to these scalars, never a dictionary on the way.
EVENT_PATHS = {('requestContext', 'http', 'method'), ('body',), ('isBase64Encoded',)}


def resources(text):
    """(type, name, body) of every resource and data block."""
    for match in re.finditer(r'^(?:resource|data) "([a-z0-9_]+)" "([a-z0-9_]+)"', text, re.M):
        yield match[1], match[2], block(text, match.end())


def logging_problems(infra):
    return [f'{name}: {why}' for name, text in infra.items() for word, why in FORBIDDEN.items() if word in text]


def role_problems(infra):
    problems = []
    for name, text in infra.items():
        for kind, label, body in resources(text):
            if 'aws_iam_role.version_count' in body and (kind, label) not in ROLE_USERS:
                problems.append(f'{name}: {kind}.{label} attaches something to the version count role')
            if (kind, label) == ('aws_iam_role', 'version_count') and re.search(r'managed_policy_arns|inline_policy', body):
                problems.append(f'{name}: the version count role carries more policies')
    policy = next(body for text in infra.values() for kind, label, body in resources(text)
                  if (kind, label) == ('aws_iam_policy_document', 'version_count'))
    actions = sorted(re.findall(r'"([a-z0-9-]+:[A-Za-z*]+)"', policy))
    if actions != ['dynamodb:Query', 'dynamodb:UpdateItem']:
        problems.append(f'the version count role may do {actions}')
    return problems


def forwarding_problems(infra):
    problems = []
    cloudfront = infra['cloudfront.tf']
    behavior = block(cloudfront, cloudfront.index('"/api/v1/*"') - 60)
    if 'origin_request_policy_id' in behavior:
        problems.append('the /api/v1/* behavior forwards viewer data through an origin request policy')
    if set(re.findall(r'cache_policy_id\s*=\s*(\S+)', behavior)) != {'aws_cloudfront_cache_policy.version_count.id'}:
        problems.append('the /api/v1/* behavior uses another cache policy')
    if 'function_association' in behavior or 'lambda_function_association' in behavior:
        problems.append('the /api/v1/* behavior runs an edge function')
    for kind in ('aws_cloudfront_cache_policy',):
        body = next(body for text in infra.values() for k, label, body in resources(text) if (k, label) == (kind, 'version_count'))
        for setting in ('cookie_behavior', 'query_string_behavior'):
            if not re.search(setting + r'\s*=\s*"none"', body):
                problems.append(f'{kind}.version_count forwards {setting}')
        headers = re.search(r'header_behavior\s*=\s*"(\w+)"', body)[1]
        items = re.findall(r'"([^"]+)"', (re.search(r'items\s*=\s*\[([^\]]*)\]', body) or ['', ''])[1])
        if (headers, items) != ('none', []):
            problems.append(f'{kind}.version_count forwards headers {headers} {items}')
    if not re.search(r'authorization_type\s*=\s*"AWS_IAM"', infra['version-count.tf']):
        problems.append('the function URL accepts unsigned requests')
    return problems


def handler_problems(source):
    """The handler reads the method and the body and nothing else from the event, and never logs."""
    problems = [word for word in ('print(', 'import logging', 'logging.', 'sys.stderr', 'traceback', 'sourceIp',
                                  'userAgent', 'x-forwarded-for') if word in source.split('"""', 2)[2]]
    tree = ast.parse(source)
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}

    def keys_from_event(node):
        """The constant keys read on a chain rooted at the name event, or None for any other use."""
        keys = []
        while True:
            parent = parents.get(node)
            if isinstance(parent, ast.Subscript) and parent.value is node and isinstance(parent.slice, ast.Constant):
                keys.append(parent.slice.value)
                node = parent
            elif isinstance(parent, ast.Attribute) and parent.value is node and parent.attr == 'get' \
                    and isinstance(parents.get(parent), ast.Call) and parents[parent].args \
                    and isinstance(parents[parent].args[0], ast.Constant):
                keys.append(parents[parent].args[0].value)
                node = parents[parent]
            else:
                return keys if keys else None

    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == 'event' and isinstance(node.ctx, ast.Load):
            keys = keys_from_event(node)
            if keys is None:
                problems.append(f'line {node.lineno}: the event is used whole (aliased, passed or iterated)')
            elif tuple(keys) not in EVENT_PATHS:
                problems.append(f'line {node.lineno}: reads {keys} from the event')
    return problems


class NoIpAnywhere(unittest.TestCase):
    """What keeps "no IP address is stored" true. Narrow a rule only with the privacy page."""

    infra = {path.name: code(path.read_text()) for path in sorted((ROOT / 'infra').glob('*.tf'))}
    source = API.read_text()

    def test_the_branch_passes(self):
        self.assertEqual(logging_problems(self.infra), [])
        self.assertEqual(role_problems(self.infra), [])
        self.assertEqual(forwarding_problems(self.infra), [])
        self.assertEqual(handler_problems(self.source), [])

    def test_cache_policy_is_15_minutes(self):
        policy = next(body for text in self.infra.values() for kind, label, body in resources(text)
                      if (kind, label) == ('aws_cloudfront_cache_policy', 'version_count'))
        self.assertRegex(policy, r'\bmin_ttl\s*=\s*0\b')
        self.assertRegex(policy, r'\bdefault_ttl\s*=\s*900\b')
        self.assertRegex(policy, r'\bmax_ttl\s*=\s*900\b')

    def changed(self, name, text):
        return {**self.infra, name: code(text)}

    def test_catches_logging_added_anywhere(self):
        for addition in ('resource "aws_cloudwatch_log_delivery" "x" {\n}\n',
                         'resource "aws_cloudwatch_log_group" "x" {\n}\n',
                         'resource "aws_iam_role_policy_attachment" "runtime" {\n  role = aws_iam_role.version_count.name\n  policy_arn = "arn:aws:iam::aws:policy/CloudWatchLogsFullAccess"\n}\n'):
            infra = self.changed('extra.tf', addition)
            self.assertTrue(logging_problems(infra) or role_problems(infra), addition)

    def test_catches_any_other_policy_on_the_role(self):
        infra = self.changed('extra.tf', 'resource "aws_iam_role_policy_attachment" "runtime" {\n  role = aws_iam_role.version_count.name\n  policy_arn = var.anything\n}\n')
        self.assertTrue(role_problems(infra))

    def test_catches_forwarded_viewer_data(self):
        cloudfront = (ROOT / 'infra' / 'cloudfront.tf').read_text()
        infra = self.changed('cloudfront.tf', cloudfront.replace(
            '    cache_policy_id            = aws_cloudfront_cache_policy.version_count.id\n',
            '    cache_policy_id            = aws_cloudfront_cache_policy.version_count.id\n'
            '    origin_request_policy_id   = data.aws_cloudfront_origin_request_policy.all_viewer.id\n'))
        self.assertTrue(forwarding_problems(infra))
        infra = self.changed('cloudfront.tf', cloudfront.replace('aws_cloudfront_cache_policy.version_count.id',
                                                                 'data.aws_cloudfront_cache_policy.caching_optimized.id', 1))
        self.assertTrue(forwarding_problems(infra))
        policy = (ROOT / 'infra' / 'version-count.tf').read_text()
        infra = self.changed('version-count.tf', policy.replace('header_behavior = "none"', 'header_behavior = "allViewer"', 1))
        self.assertTrue(forwarding_problems(infra))

    def test_catches_the_event_read_any_other_way(self):
        for mutation in ("        request = event\n        request.get('headers')\n",
                         "        method = event['headers']\n",
                         "        method = event.get('requestContext', {}).get('http')['sourceIp']\n",
                         "        method = len(event)\n",
                         "        method = list(event['requestContext']['http'].values())\n",
                         "        http = event['requestContext']['http']\n        method = http['sourceIp']\n",
                         "        method = event.get('requestContext')\n"):
            source = self.source.replace("        method = event['requestContext']['http']['method']\n",
                                         mutation + "        method = event['requestContext']['http']['method']\n")
            self.assertNotEqual(source, self.source)
            self.assertTrue(handler_problems(source), mutation)

if __name__ == '__main__':
    unittest.main()
