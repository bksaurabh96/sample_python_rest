from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class RestHandler(BaseHTTPRequestHandler):

    def _send_response(self, code, data):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_GET(self):
        if self.path == "/":
            self._send_response(200, {"message": "Hello REST API"})
        elif self.path == "/health":
            self._send_response(200, {"status": "UP"})
        else:
            self._send_response(404, {"error": "Not Found"})

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self._send_response(400, {"error": "Invalid JSON"})
            return

        self._send_response(200, {
            "received": data
        })

def run():
    server = HTTPServer(("0.0.0.0", 8000), RestHandler)
    print("REST API running on port 8000")
    server.serve_forever()

if __name__ == "__main__":
    run()
