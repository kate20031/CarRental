def register_dashboard_routes(
    router,
    dashboard_controller,
    auth_middleware,
    admin_role_middleware,
    client_role_middleware
):
    router.add(
        "GET",
        "/client/dashboard",
        dashboard_controller.client_dashboard,
        middlewares=[auth_middleware, client_role_middleware]
    )

    router.add(
        "GET",
        "/admin/dashboard",
        dashboard_controller.admin_dashboard,
        middlewares=[auth_middleware, admin_role_middleware]
    )