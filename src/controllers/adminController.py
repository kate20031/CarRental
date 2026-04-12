from src.core.mvc.controllerBase import ControllerBase
from src.services.adminService import AdminService
from src.core.logger.logger import logger


class AdminController(ControllerBase):
    def __init__(self, admin_service, view_engine):
        self.admin_service = admin_service
        self.view_engine = view_engine

    def orders(self, request):
        orders = self.admin_service.get_all_orders()

        return self.render("admin/orders.html", {
            "orders": orders
        })

    def approve_order(self, request):
        order_id = int(request.get("data", {}).get("order_id"))

        self.admin_service.approve_order(order_id)

        logger.info(f"Order {order_id} approved")

        return self.redirect("/admin/orders")

    def reject_order(self, request):
        data = request.get("data", {})

        self.admin_service.reject_order(
            int(data.get("order_id")),
            data.get("reason")
        )

        logger.info(f"Order {data.get('order_id')} rejected")

        return self.redirect("/admin/orders")

    def returns(self, request):
        returns = self.admin_service.get_returns()
        orders = self.admin_service.get_orders_for_return()

        return self.render("admin/returns.html", {
            "returns": returns,
            "orders": orders
        })

    def register_return(self, request):
        data = request.get("data", {})

        self.admin_service.register_return(
            int(data.get("order_id")),
            data.get("fuel_level"),
            data.get("mileage"),
            data.get("notes")
        )

        logger.info(f"Return registered for order {data.get('order_id')}")

        return self.redirect("/admin/returns")


    def create_damage(self, request):
        data = request.get("data", {})

        self.admin_service.create_damage_invoice(
            int(data.get("order_id")),
            data.get("description"),
            float(data.get("cost"))
        )

        logger.info(f"Damage invoice created for order {data.get('order_id')}")

        return self.redirect("/admin/damages")


    def damages(self, request):
        damages = self.admin_service.get_damages()
        orders = self.admin_service.get_orders_for_damages()

        return self.render("admin/damages.html", {
            "damages": damages,
            "orders": orders
        })