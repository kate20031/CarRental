from src.controllers.orderController import OrderController
from src.middlewares.authMiddleware import AuthMiddleware
from src.middlewares.guardMiddleware import GuardMiddleware


def register_order_routes(router_table):
    order_controller = OrderController()

    auth_middleware = AuthMiddleware()
    guard_middleware = GuardMiddleware()

    router_table.add(
        "GET",
        "/orders/create",
        order_controller.create_page,
        [auth_middleware, guard_middleware]
    )

    router_table.add(
        "POST",
        "/orders/create",
        order_controller.create,
        [auth_middleware, guard_middleware]
    )

    router_table.add(
        "GET",
        "/orders/my",
        order_controller.my_orders,
        [auth_middleware, guard_middleware]
    )

    router_table.add(
        "GET",
        "/orders/details",
        order_controller.details,
        [auth_middleware, guard_middleware]
    )

    router_table.add(
        "POST",
        "/orders/pay",
        order_controller.pay,
        [auth_middleware, guard_middleware]
    )