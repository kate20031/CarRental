from src.controllers.adminController import AdminController
from src.middlewares.authMiddleware import AuthMiddleware
from src.middlewares.guardMiddleware import GuardMiddleware
from src.middlewares.roleMiddleware import RoleMiddleware


def register_admin_routes(router_table, admin_controller, middlewares):

    router_table.add(
        "GET",
        "/admin/orders",
        admin_controller.orders,
        middlewares
    )

    router_table.add(
        "POST",
        "/admin/orders/approve",
        admin_controller.approve_order,
        middlewares
    )

    router_table.add(
        "POST",
        "/admin/orders/reject",
        admin_controller.reject_order,
        middlewares
    )

    router_table.add(
        "GET",
        "/admin/returns",
        admin_controller.returns,
        middlewares
    )

    router_table.add(
        "POST",
        "/admin/returns/create",
        admin_controller.register_return,
        middlewares
    )

    router_table.add(
        "GET",
        "/admin/damages",
        admin_controller.damages,
        middlewares
    )

    router_table.add(
        "POST",
        "/admin/damages/create",
        admin_controller.create_damage,
        middlewares
    )
