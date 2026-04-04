from http.server import BaseHTTPRequestHandler, HTTPServer
import os

from src.core.logger.logger import logger
from src.core.router.requestHandler import RequestHandler
from src.core.router.router import Router
from src.core.router.routerTable import RouterTable

from src.routes.authRoutes import register_auth_routes
from src.routes.carRoutes import register_car_routes
from src.routes.orderRoutes import register_order_routes
from src.routes.adminRoutes import register_admin_routes
from src.routes.indexRoutes import register_index_routes


def build_router():
    router_table = RouterTable()

    register_index_routes(router_table)
    register_auth_routes(router_table)
    register_car_routes(router_table)
    register_order_routes(router_table)
    register_admin_routes(router_table)

    return Router(router_table)


class CustomHttpRequestHandler(BaseHTTPRequestHandler):
    router = build_router()
    request_handler = RequestHandler(router)

    def do_GET(self):
        self._handle_request()

    def do_POST(self):
        self._handle_request()

    def _handle_request(self):
        try:
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length) if content_length > 0 else b""

            headers = {key: value for key, value in self.headers.items()}

            if self.path.startswith("/static/"):
                self._serve_static()
                return

            response = self.request_handler.handle(
                method=self.command,
                path=self.path,
                headers=headers,
                body=body
            )

            self._send_response(response)

        except Exception as error:
            logger.error(f"HTTP server error: {str(error)}")
            self.send_response(500)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<h1>500 Internal Server Error</h1>")

    def _send_response(self, response: dict):
        status = response.get("status", 200)
        headers = response.get("headers", {})
        body = response.get("body", "")

        if isinstance(body, str):
            body = body.encode("utf-8")

        self.send_response(status)

        for key, value in headers.items():
            self.send_header(key, value)

        if "Content-Type" not in headers:
            self.send_header("Content-Type", "text/html; charset=utf-8")

        self.end_headers()
        self.wfile.write(body)

    def _serve_static(self):
        relative_path = self.path[len("/static/"):]
        file_path = os.path.join(os.getcwd(), "src", "static", relative_path)

        if not os.path.exists(file_path) or not os.path.isfile(file_path):
            logger.warning(f"Static file not found: {file_path}")
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Static file not found")
            return

        content_type = self._get_content_type(file_path)

        with open(file_path, "rb") as file:
            content = file.read()

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(content)

    @staticmethod
    def _get_content_type(file_path: str):
        if file_path.endswith(".css"):
            return "text/css; charset=utf-8"
        if file_path.endswith(".js"):
            return "application/javascript; charset=utf-8"
        if file_path.endswith(".png"):
            return "image/png"
        if file_path.endswith(".jpg") or file_path.endswith(".jpeg"):
            return "image/jpeg"
        if file_path.endswith(".svg"):
            return "image/svg+xml"
        if file_path.endswith(".ico"):
            return "image/x-icon"
        if file_path.endswith(".html"):
            return "text/html; charset=utf-8"
        return "application/octet-stream"

    def log_message(self, format, *args):
        logger.info("%s - %s" % (self.address_string(), format % args))


def run_server(host="127.0.0.1", port=8000):
    server = HTTPServer((host, port), CustomHttpRequestHandler)
    logger.info(f"Server started at http://{host}:{port}")
    print(f"Server started at http://{host}:{port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("Server stopped manually")
        print("\nServer stopped")
    finally:
        server.server_close()
        logger.info("Server connection closed")


if __name__ == "__main__":
    run_server()