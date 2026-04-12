def register_order_routes(router_table, order_controller, middlewares):

    router_table.add(
        "GET",
        "/orders/create",
        order_controller.create_page,
        middlewares
    )

    router_table.add(
        "POST",
        "/orders/create",
        order_controller.create,
        middlewares
    )

    router_table.add(
        "GET",
        "/orders/my",
        order_controller.my_orders,
        middlewares
    )

    router_table.add(
        "GET",
        "/orders/details",
        order_controller.details,
        middlewares
    )

    router_table.add(
        "POST",
        "/orders/pay",
        order_controller.pay,
        middlewares
    )