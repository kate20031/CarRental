def register_index_routes(router, dashboard_controller):
    router.add("GET", "/", dashboard_controller.index)
    router.add("GET", "/dashboard", dashboard_controller.index)