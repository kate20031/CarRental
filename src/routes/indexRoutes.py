from src.controllers.dashboardController import DashboardController
from src.middlewares.authMiddleware import AuthMiddleware
from src.middlewares.guardMiddleware import GuardMiddleware


def register_index_routes(router_table):
    dashboard_controller = DashboardController()

    auth_middleware = AuthMiddleware()
    guard_middleware = GuardMiddleware()

    router_table.add(
        "GET",
        "/",
        lambda request: {
            "status": 302,
            "headers": {
                "Location": "/dashboard"
            },
            "body": ""
        }
    )

    router_table.add(
        "GET",
        "/dashboard",
        dashboard_controller.index,
        [auth_middleware, guard_middleware]
    )