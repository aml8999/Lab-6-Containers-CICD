"""Local teaching probe. No accounts, payments, real orders, or production use."""
import json
import math
import os
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BUILD = os.getenv('BUILD_ID', 'local-demo')
BROKEN = os.getenv('BROKEN', 'false') == 'true'
LOCK = threading.Lock()
MODE = 'healthy'
EVENTS = []

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, status, value, content='application/json'):
        raw = (json.dumps(value) if content == 'application/json' else value).encode()
        self.send_response(status)
        self.send_header('Content-Type', content)
        self.send_header('Content-Length', str(len(raw)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == '/':
            return self.send(200, Path(__file__).with_name('index.html').read_text(), 'text/html; charset=utf-8')
        if self.path == '/health':
            return self.send(200, {'process': 'running', 'build': BUILD})
        if self.path == '/metrics':
            with LOCK:
                events = list(EVENTS)
                mode = MODE
            durations = sorted(e['duration_ms'] for e in events)
            errors = sum(e['status'] >= 500 for e in events)
            return self.send(200, {'build': BUILD, 'mode': mode, 'requests': len(events),
                'errors': errors, 'error_percent': round(100 * errors / len(events), 1) if events else 0,
                'p95_ms': durations[math.ceil(.95 * len(durations)) - 1] if durations else 0,
                'events': events[-25:]})
        return self.send(404, {'error': 'not_found'})

    def do_POST(self):
        global MODE
        # Browser controls are same-origin. The lab binds its port to localhost.
        if self.headers.get('Origin') and self.headers['Origin'] != 'http://' + self.headers.get('Host', ''):
            return self.send(403, {'error': 'origin_refused'})
        if self.path.startswith('/mode/'):
            mode = self.path.split('/')[-1]
            if mode not in ('healthy', 'errors', 'slow'):
                return self.send(400, {'error': 'invalid_mode'})
            with LOCK:
                MODE = mode
            return self.send(200, {'mode': mode})
        if self.path == '/reset-metrics':
            with LOCK:
                EVENTS.clear()
            return self.send(200, {'reset': True})
        if self.path != '/cancel':
            return self.send(404, {'error': 'not_found'})
        start = time.perf_counter()
        with LOCK:
            mode = MODE
        delay = 0.35 if mode == 'slow' else 0
        if delay:
            time.sleep(delay)
        status = 503 if BROKEN or mode == 'errors' else 200
        event = {'request_id': str(uuid.uuid4())[:12], 'build': BUILD, 'route': '/cancel',
                 'status': status, 'mode': mode, 'duration_ms': round((time.perf_counter()-start)*1000, 2),
                 'time_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                 'cause': 'broken_build' if BROKEN else ('injected_error' if mode == 'errors' else mode)}
        with LOCK:
            EVENTS.append(event)
        print(json.dumps(event), flush=True)
        self.send(status, {'state': 'Cancelled' if status == 200 else 'Unknown', **event})

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.getenv('PORT', '8080'))), Handler).serve_forever()
