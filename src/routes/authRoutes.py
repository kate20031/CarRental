def register_auth_routes(router, auth_controller):
    router.add("GET", "/login", auth_controller.login_page)
    router.add("POST", "/login", auth_controller.login)
    router.add("GET", "/logout", auth_controller.logout)
    router.add("GET", "/register", auth_controller.register_page)
    router.add("POST", "/register", auth_controller.register)