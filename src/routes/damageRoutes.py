def register_damage_routes(router_table, damage_controller, middlewares):

    router_table.add(
        "POST",
        "/damages/pay",
        damage_controller.pay_damage,
        middlewares
    )