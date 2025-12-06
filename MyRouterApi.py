import re
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class MyRouterApi(BaseHTTPRequestHandler):
    def do_GET(self):
        print("GET..........")
        print("DEBUG PATH RAW:", repr(self.path))
        path = self.path

        match = re.fullmatch(r"/api/([^/]+)/([^/]+)/?", path)
        if match:
            name, age = match.groups()
            print("DEBUG MATCH:", name, age)
            self.handle_api(name, age)
        else:
            self.handle_not_found()

    def handle_api(self, name, age):
        data = {"status": "OK", "name": name, "age": age}
        response = json.dumps(data)

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(response.encode())

    def handle_not_found(self):
        self.send_response(404)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"404 Not Found")

server = HTTPServer(("localhost", 8080), MyRouterApi)
print("Server running on http://localhost:8080")
server.serve_forever()
