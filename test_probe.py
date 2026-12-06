"""Prepared black-box checks. Students inspect results; they do not edit tests."""
import json
import os
import time
import urllib.request
import urllib.error

base = os.getenv('TEST_URL', 'http://127.0.0.1:8080')
def call(path, method='GET'):
    try:
        with urllib.request.urlopen(urllib.request.Request(base+path, method=method), timeout=3) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)

for attempt in range(40):
    try:
        status, data = call('/health')
        break
    except urllib.error.URLError:
        time.sleep(.25)
else:
    raise SystemExit('FAIL: service did not start')
assert status == 200, 'FAIL: process health'
print('PASS: process health', flush=True)
status, data = call('/cancel', 'POST')
assert status == 200 and data['state'] == 'Cancelled', 'FAIL: healthy cancellation probe must return 200 and Cancelled'
print('PASS: healthy cancellation probe', flush=True)
status, metrics = call('/metrics')
assert status == 200 and metrics['requests'] >= 1, 'FAIL: request measurement'
print('PASS: request measurement', flush=True)
print('These checks do not prove access control, concurrency, persistence, or the full SaaS specification.', flush=True)
