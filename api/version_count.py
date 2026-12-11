"""The anonymous version count behind app.put.gd/versions.

POST /api/v1/version-count with exactly
  {"version": "26.1209.8533-nightly", "week": bool, "month": bool, "new": bool, "updated": bool, "kept": bool}
adds one to separate counters; GET returns the current in-progress and recent completed days,
weeks and months for the page.

Privacy rules this file keeps, which tools/test_version_count.py checks:
- It reads the method and the body of the request and nothing else: no headers, no source
  address, no user agent. CloudFront forwards X-Forwarded-For to every origin, so the address is
  in the event; it is never read, stored or returned.
- It never prints or logs. The function's role has no CloudWatch Logs permission either, so even
  the runtime's own lines and an unhandled error's traceback go nowhere.
- Each flag is its own counter. The combination of flags in one request is never stored.
"""
import base64
import datetime
import json
import re
import time
import urllib.request

import boto3

TABLE = 'putgd-version-counts'
FEED = 'https://app.put.gd/update/v1/{}.json'
VERSION = re.compile(r'^([2-9][0-9])\.([1-9][0-9]{2,3})\.([1-9][0-9]{0,8})(-nightly)?$')
FLAGS = ('week', 'month', 'new', 'updated', 'kept')
MAX_BODY = 160
DAY_TTL = 90 * 86400
PERIOD_TTL = 400 * 86400

_table = None
_client = None
_latest = {}  # channel -> (checked at, last version read from the feed, or None)


def table():
    global _table
    if _table is None:
        _table = boto3.resource('dynamodb').Table(TABLE)
    return _table


def client():
    global _client
    if _client is None:
        _client = boto3.client('dynamodb')
    return _client


def key(version):
    """Sort key of a release version: date, commit count, stable after the nightly of the same."""
    match = VERSION.match(version)
    return int(match[1]), int(match[2]), int(match[3]), 0 if match[4] else 1


def version_date(version):
    match = VERSION.match(version)
    try:
        return datetime.date(2000 + int(match[1]), int(match[2]) // 100, int(match[2]) % 100)
    except ValueError:
        return None


def latest(channel, now, fetch=None):
    """The channel's newest release in the update feed, read at most every 10 minutes. A failed
    read keeps the last version read; None only when none was ever read."""
    cached = _latest.get(channel)
    if cached and now - cached[0] < 600:
        return cached[1]
    version = cached[1] if cached else None
    try:
        if fetch:
            document = fetch(channel)
        else:
            with urllib.request.urlopen(FEED.format(channel), timeout=2) as answer:
                document = json.loads(answer.read(65536))
        candidate = document['release']['version']
        if isinstance(candidate, str) and VERSION.match(candidate):
            version = candidate
    except Exception:  # noqa: BLE001 - an unreadable feed keeps the last version read
        pass
    _latest[channel] = (now, version)
    return version


def released(version, today, now, fetch=None):
    """True for a release: dated no later than tomorrow and no newer than its channel's feed.
    None when the feed has never been readable, so the app tries again within the hour."""
    date = version_date(version)
    if date is None or date > today + datetime.timedelta(days=1):
        return False
    newest = latest('nightly' if version.endswith('-nightly') else 'stable', now, fetch)
    if newest is None:
        return None
    return key(version) <= key(newest)


def parse(raw):
    """The body as the app sends it, or None."""
    if not isinstance(raw, str) or len(raw) > MAX_BODY * 2:
        return None
    try:
        body = json.loads(raw)
    except ValueError:
        return None
    if not isinstance(body, dict) or set(body) != {'version', *FLAGS}:
        return None
    if not isinstance(body['version'], str) or not VERSION.match(body['version']):
        return None
    if not all(isinstance(body[flag], bool) for flag in FLAGS):
        return None
    if body['new'] and (not body['week'] or not body['month'] or body['updated'] or body['kept']):
        return None
    if body['kept'] and not body['month']:
        return None
    return body


def iso_week(day):
    year, week, _ = day.isocalendar()
    return f'{year:04d}-W{week:02d}'


def update(pk, sk, counters, expires):
    """One counter row's update in a transaction: ADD 1 to each counter, set the expiry once."""
    names = {f'#{name}': name for name in counters}
    values = {f':{name}': {'N': '1'} for name in counters}
    names['#expires'] = 'expires'
    values[':expires'] = {'N': str(expires)}
    return {'Update': {
        'TableName': TABLE,
        'Key': {'pk': {'S': pk}, 'sk': {'S': sk}},
        'UpdateExpression': 'ADD ' + ', '.join(f'#{name} :{name}' for name in counters) + ' SET #expires = if_not_exists(#expires, :expires)',
        'ExpressionAttributeNames': names,
        'ExpressionAttributeValues': values,
    }}


def count(body, now):
    """Every counter one ping touches, in one transaction: all of them or none."""
    day = datetime.datetime.fromtimestamp(now, datetime.timezone.utc).date()
    version = body['version']
    channel = 'nightly' if version.endswith('-nightly') else 'stable'
    items = [update(f'D#{day.isoformat()}', version, ['active'] + [f for f in ('new', 'updated') if body[f]], int(now) + DAY_TTL)]
    if body['week']:
        items.append(update(f'W#{iso_week(day)}', channel, ['active'] + (['new'] if body['new'] else []), int(now) + PERIOD_TTL))
    if body['month']:
        items.append(update(f'M#{day.strftime("%Y-%m")}', channel, ['active'] + [f for f in ('kept', 'new') if body[f]], int(now) + PERIOD_TTL))
    client().transact_write_items(TransactItems=items)


def rows(pk):
    answer = table().query(KeyConditionExpression='pk = :pk', ExpressionAttributeValues={':pk': pk})
    result = {}
    for item in answer.get('Items', []):
        counters = {name: int(item[name]) for name in ('active', 'new', 'updated', 'kept')
                    if name in item and int(item[name]) > 0}
        if counters:
            result[item['sk']] = counters
    return result


def summary(now, fetch=None):
    """Current in-progress UTC day, ISO week and month alongside recent completed periods."""
    today = datetime.datetime.fromtimestamp(now, datetime.timezone.utc).date()
    days = [today - datetime.timedelta(days=n) for n in range(0, 8)]
    this_week = today - datetime.timedelta(days=today.weekday())
    weeks = [this_week - datetime.timedelta(weeks=n) for n in (0, 1, 2)]
    first = today.replace(day=1)
    months = [first]
    for _ in range(3):
        first = (first - datetime.timedelta(days=1)).replace(day=1)
        months.append(first)
    return {
        'generatedAt': datetime.datetime.fromtimestamp(now, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'latest': {channel: latest(channel, now, fetch) for channel in ('stable', 'nightly')},
        'days': [{'day': day.isoformat(), 'inProgress': i == 0, 'versions': rows(f'D#{day.isoformat()}')}
                 for i, day in enumerate(days)],
        'weeks': [{'week': iso_week(week), 'inProgress': i == 0, 'channels': rows(f'W#{iso_week(week)}')}
                  for i, week in enumerate(weeks)],
        'months': [{'month': month.strftime('%Y-%m'), 'inProgress': i == 0, 'channels': rows(f'M#{month.strftime("%Y-%m")}')}
                   for i, month in enumerate(months)],
    }


def reply(status, body=None, cache='no-store'):
    answer = {'statusCode': status, 'headers': {'cache-control': cache}}
    if body is not None:
        answer['headers']['content-type'] = 'application/json'
        answer['body'] = json.dumps(body, separators=(',', ':'), sort_keys=True)
    return answer


def handler(event, context, fetch=None):
    try:
        method = event['requestContext']['http']['method']
        now = time.time()
        if method == 'GET':
            return reply(200, summary(now, fetch), 'public, max-age=900')
        if method != 'POST':
            return reply(405)
        raw = event.get('body') or ''
        if event.get('isBase64Encoded'):
            if len(raw) > MAX_BODY * 2:
                return reply(400)
            raw = base64.b64decode(raw).decode('utf-8', 'replace')
        body = parse(raw)
        if body is None:
            return reply(400)
        today = datetime.datetime.fromtimestamp(now, datetime.timezone.utc).date()
        # Not (yet) a release: 422, so an install whose release the feed doesn't list yet tries
        # again within the hour and is counted once it does. No feed read yet: 503, likewise.
        verdict = released(body['version'], today, now, fetch)
        if verdict is None:
            return reply(503)
        if not verdict:
            return reply(422)
        count(body, now)
        return reply(204)
    except Exception:  # noqa: BLE001 - nothing is logged; the app tries again within the hour
        return reply(500)
