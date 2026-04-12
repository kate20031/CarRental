from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

from src.core.logger.logger import logger
from src.core.router.routerTable import RouterTable
from src.core.router.router import Router
from src.core.router.requestHandler import RequestHandler
from src.bootstrap import build_application


def build_router():
    router_table = RouterTable()
    build_application(router_table, logger)
    return Router(router_table)


class CustomHttpRequestHandler(BaseHTTPRequestHandler):
    router = build_router()

    def do_GET(self):
        if self.path.startswith("/static/"):
            self._serve_static()
            return
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")

    def _serve_static(self):
        try:
            project_root = Path(__file__).resolve().parents[3]
            relative_path = self.path.lstrip("/")
            file_path = project_root / "src" / relative_path.replace("static/", "static/", 1)

            if not file_path.exists() or not file_path.is_file():
                self.send_response(404)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write(b"Static file not found")
                return

            if file_path.suffix == ".css":
                content_type = "text/css; charset=utf-8"
            elif file_path.suffix == ".js":
                content_type = "application/javascript; charset=utf-8"
            elif file_path.suffix == ".png":
                content_type = "image/png"
            elif file_path.suffix in [".jpg", ".jpeg"]:
                content_type = "image/jpeg"
            else:
                content_type = "application/octet-stream"

            with open(file_path, "rb") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.end_headers()
            self.wfile.write(content)

        except Exception:
            logger.exception("Static file serving error")
            self.send_response(500)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Internal Server Error")

    def _handle(self, method: str):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length > 0 else b""

        headers = {key: value for key, value in self.headers.items()}

        request_handler = RequestHandler(self.router)
        response = request_handler.handle(method, self.path, headers, body)

        status = response.get("status", 200)
        response_headers = response.get("headers", {})
        response_body = response.get("body", "")

        if isinstance(response_body, str):
            response_body = response_body.encode("utf-8")

        self.send_response(status)

        for header_name, header_value in response_headers.items():
            self.send_header(header_name, header_value)

        self.end_headers()
        self.wfile.write(response_body)

    def log_message(self, format, *args):
        logger.info('%s - "%s"' % (self.address_string(), format % args))


def run():
    server_address = ("127.0.0.1", 8000)
    httpd = HTTPServer(server_address, CustomHttpRequestHandler)

    logger.info("Server started at http://127.0.0.1:8000")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logger.info("Server stopped")
    finally:
        httpd.server_close()
        logger.info("Server connection closed")


if __name__ == "__main__":
    run()