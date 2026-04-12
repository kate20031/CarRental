from src.core.logger.logger import logger


from src.core.mvc.controllerBase import ControllerBase


class OrderController(ControllerBase):

    def __init__(self, order_service):
        super().__init__()
        self.order_service = order_service

    def create_page(self, request):
        car_id = int(request.get("query", {}).get("car_id"))

        return self.render("orders/create.html", {
            "car_id": car_id,
            "user": request.get("user")
        })

    def create(self, request):
        user = request.get("user")
        data = request.get("data", {})

        car_id = int(data.get("car_id"))
        rent_start = data.get("rent_start")
        rent_end = data.get("rent_end")

        try:
            self.order_service.create_order(
                user["id"],
                car_id,
                user.get("full_name") or user["username"],
                user.get("passport_data"),
                rent_start,
                rent_end
            )

            return self.redirect("/client/dashboard")

        except Exception as e:
            active_orders = self.order_service.get_active_orders_by_user(user["id"])
            available_cars = self.order_service.car_dao.find_available()

            return self.render("customer/dashboard.html", {
                "user": user,
                "active_orders": active_orders,
                "available_cars": available_cars,
                "error": str(e)
            })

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

        return self.redirect("/client/dashboard")