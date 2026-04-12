class DashboardController:
    def __init__(self, view_engine, car_service=None, order_service=None, admin_service=None):
        self.view_engine = view_engine
        self.car_service = car_service
        self.order_service = order_service
        self.admin_service = admin_service

    def index(self, request: dict):
        user = request.get("user") or request.get("session")

        if not user:
            return {
                "status": 302,
                "headers": {"Location": "/login"},
                "body": ""
            }

        if user["role"] == "admin":
            return {
                "status": 302,
                "headers": {"Location": "/admin/dashboard"},
                "body": ""
            }

        return {
            "status": 302,
            "headers": {"Location": "/client/dashboard"},
            "body": ""
        }

    def client_dashboard(self, request: dict):
        user = request.get("user") or request.get("session")

        active_orders = []
        available_cars = []
        damages = []

        if self.order_service:
            active_orders = self.order_service.get_active_orders_by_user(user["id"])

        if self.car_service:
            available_cars = self.car_service.get_available_cars(limit=5)

        if self.admin_service:
            damages = self.admin_service.damage_invoice_dao.find_by_user(user["id"])

        error = request.get("session", {}).pop("error", None)

        html = self.view_engine.render("customer/dashboard.html", {
            "title": "Client Dashboard",
            "user": user,
            "active_orders": active_orders,
            "available_cars": available_cars,
            "damages": damages,
            "error": error
        })

        return {
            "status": 200,
            "headers": {"Content-Type": "text/html; charset=utf-8"},
            "body": html
        }
    def admin_dashboard(self, request: dict):
        user = request.get("user") or request.get("session")

        stats = {
            "total_cars": 0,
            "available_cars": 0,
            "rented_cars": 0,
            "pending_orders": 0,
            "pending_returns": 0,
            "unpaid_damage_invoices": 0,
        }
        latest_orders = []

        if self.admin_service:
            stats = self.admin_service.get_dashboard_stats()
            latest_orders = self.admin_service.get_latest_orders(limit=5)

        html = self.view_engine.render("admin/dashboard.html", {
            "title": "Admin Dashboard",
            "user": user,
            "stats": stats,
            "latest_orders": latest_orders,
        })

        return {
            "status": 200,
            "headers": {"Content-Type": "text/html; charset=utf-8"},
            "body": html
        }