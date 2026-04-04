from src.controllers.authController import AuthController
from src.middlewares.authMiddleware import AuthMiddleware


def register_auth_routes(router_table):
    auth_controller = AuthController()
    auth_middleware = AuthMiddleware()

    router_table.add(
        "GET",
        "/login",
        auth_controller.login_page,
        [auth_middleware]
    )

    router_table.add(
        "POST",
        "/login",
        auth_controller.login
    )

    router_table.add(
        "POST",
        "/logout",
        auth_controller.logout,
        [auth_middleware]
    )