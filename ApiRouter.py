from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

import json

class MyRouter(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)
        route = parsed.path
        if route == "/":
            self.handle_home()
        elif route == "/about":
            self.handle_about()
        elif route == "/api":
            self.handle_api(parsed)
        else:
            self.handle_not_found()

        # ------------------ ROUTES ------------------
    def handle_home(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>Welcome to the Home Page!</h1>")

    def handle_about(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>About Page</h1><p>This is a basic routing example.</p>")

    def handle_api(self, parsed):
        params = parse_qs(parsed.query)
        name = params.get("name", ["unknown"])[0]
        if name == "david":
            data = {"status": "King", "name": name}
        else:
            data = {"status": "OK", "name": name}

        response = json.dumps(data)

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(response.encode())

    def handle_not_found(self):
        self.send_response(404)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>404 Not Found</h1>")

# ------------------ START SERVER ------------------

server = HTTPServer(("localhost", 80), MyRouter)
print("Server listening at http://localhost:80")
server.serve_forever()