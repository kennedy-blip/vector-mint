from http.server import BaseHTTPRequestHandler
import json
from python_mint.asset_validator import validate_svg
from python_mint.boolean_geometry import polygon_area

class handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_json(200, {'ok': True})

    def do_GET(self):
        if self.path == '/health':
            return self.send_json(200, {'ok': True, 'service': 'vector-mint-api', 'version': '1.0.0'})
        self.send_json(404, {'ok': False, 'error': 'Not found'})

    def do_POST(self):
        try:
            data = json.loads(self.rfile.read(int(self.headers.get('Content-Length', '0'))) or b'{}')
        except (ValueError, json.JSONDecodeError):
            return self.send_json(400, {'ok': False, 'error': 'Invalid JSON'})
        if self.path == '/asset/validate':
            return self.send_json(200, validate_svg(data.get('svg', '')))
        if self.path == '/boolean/validate':
            points = data.get('points', [])
            if not isinstance(points, list) or len(points) < 3:
                return self.send_json(400, {'ok': False, 'error': 'At least 3 points are required'})
            return self.send_json(200, {'ok': True, 'area': polygon_area(points)})
        if self.path == '/sync':
            return self.send_json(501, {'ok': False, 'error': 'Cloud sync storage is not configured'})
        self.send_json(404, {'ok': False, 'error': 'Not found'})
