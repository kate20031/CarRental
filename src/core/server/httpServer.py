from http.server import BaseHTTPRequestHandler, HTTPServer
from src.core.router.router import handle_request

class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        handle_request(self, "GET")

    def do_POST(self):
        handle_request(self, "POST")


def run():
    server = HTTPServer(("localhost", 3000), RequestHandler)
    print("Server running http://localhost:3000")
    server.serve_forever()


if __name__ == "__main__":
    run()