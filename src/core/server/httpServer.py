import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from src.core.router.router import handle_request

class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        handle_request(self, "GET")

        if self.path.startswith("/static/"):
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            file_path = os.path.join(base_dir, self.path.lstrip("/"))
            self.send_response(200)

            if os.path.exists(file_path):
                self.send_response(200)

                if file_path.endswith(".css"):
                    self.send_header("Content-Type", "text/css")

                self.end_headers()

                with open(file_path, "rb") as f:
                    self.wfile.write(f.read())
                return


    def do_POST(self):
        handle_request(self, "POST")


def run():
    server = HTTPServer(("localhost", 3000), RequestHandler)
    print("Server running http://localhost:3000")
    server.serve_forever()


if __name__ == "__main__":
    run()