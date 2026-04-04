from src.controllers.carController import CarController
from src.middlewares.authMiddleware import AuthMiddleware
from src.middlewares.guardMiddleware import GuardMiddleware
from src.middlewares.roleMiddleware import RoleMiddleware


def register_car_routes(router_table):
    car_controller = CarController()

    auth_middleware = AuthMiddleware()
    guard_middleware = GuardMiddleware()
    admin_middleware = RoleMiddleware("admin")

    # доступно авторизованим користувачам
    router_table.add(
        "GET",
        "/cars",
        car_controller.list,
        [auth_middleware, guard_middleware]
    )

    # тільки admin
    router_table.add(
        "GET",
        "/cars/create",
        car_controller.create_page,
        [auth_middleware, guard_middleware, admin_middleware]
    )

    router_table.add(
        "POST",
        "/cars/create",
        car_controller.create,
        [auth_middleware, guard_middleware, admin_middleware]
    )

    router_table.add(
        "GET",
        "/cars/edit",
        car_controller.edit_page,
        [auth_middleware, guard_middleware, admin_middleware]
    )

    router_table.add(
        "POST",
        "/cars/edit",
        car_controller.edit,
        [auth_middleware, guard_middleware, admin_middleware]
    )

    router_table.add(
        "POST",
        "/cars/delete",
        car_controller.delete,
        [auth_middleware, guard_middleware, admin_middleware]
    )