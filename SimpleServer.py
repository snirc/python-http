from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Send HTTP response code 200 (OK)
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        # Response body
        message = "<h1 style='color: blue;'>Hello from Python HTTP server!</h1>"
        self.wfile.write(message.encode())

# Server address (IP, PORT)
server_address = ("", 80)

httpd = HTTPServer(server_address, SimpleHandler)

print("Server running on http://localhost:8080")
httpd.serve_forever()