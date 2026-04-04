from src.core.mvc.controllerBase import ControllerBase
from src.services.orderService import OrderService
from src.core.logger.logger import logger


class OrderController(ControllerBase):

    def __init__(self):
        super().__init__()
        self.order_service = OrderService()

    def create_page(self, request):
        car_id = int(request.get("query", {}).get("car_id"))

        return self.render("orders/create.html", {
            "car_id": car_id,
            "user": request.get("user")
        })

    def create(self, request):
        data = request.get("data", {})
        user = request.get("user")

        self.order_service.create_order(
            user["id"],
            int(data.get("car_id")),
            data.get("passport_data"),
            data.get("rental_start"),
            data.get("rental_end")
        )

        logger.info(f"Order created by user {user['id']}")

        return self.redirect("/orders/my")

    def my_orders(self, request):
        user = request.get("user")

        orders = self.order_service.get_user_orders(user["id"])

        return self.render("orders/my_orders.html", {
            "orders": orders,
            "user": user
        })

    def details(self, request):
        order_id = int(request.get("query", {}).get("id"))
        order = self.order_service.get_order(order_id)

        return self.render("orders/details.html", {
            "order": order,
            "user": request.get("user")
        })

    def pay(self, request):
        data = request.get("data", {})

        self.order_service.pay_order(int(data.get("order_id")))

        logger.info(f"Order {data.get('order_id')} paid")

        return self.redirect("/orders/my")