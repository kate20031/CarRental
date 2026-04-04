from datetime import datetime

from src.dao.orderDAO import OrderDAO
from src.dao.carDAO import CarDAO
from src.dao.paymentDAO import PaymentDAO


class OrderService:
    def __init__(self):
        self.order_dao = OrderDAO()
        self.car_dao = CarDAO()
        self.payment_dao = PaymentDAO()

    @staticmethod
    def calculate_total_price(price_per_day: float, rental_start: str, rental_end: str) -> float:
        start_date = datetime.strptime(rental_start, "%Y-%m-%d").date()
        end_date = datetime.strptime(rental_end, "%Y-%m-%d").date()

        if end_date < start_date:
            raise ValueError("Rental end date cannot be earlier than rental start date")

        days = (end_date - start_date).days + 1
        return round(days * float(price_per_day), 2)

    def create_order(
        self,
        user_id: int,
        car_id: int,
        passport_data: str,
        rental_start: str,
        rental_end: str
    ):
        if not passport_data:
            raise ValueError("Passport data is required")

        car = self.car_dao.get_by_id(car_id)

        if not car:
            raise ValueError("Car not found")

        if car["status"] != "available":
            raise ValueError("Car is not available")

        total_price = self.calculate_total_price(
            car["price_per_day"],
            rental_start,
            rental_end
        )

        order = self.order_dao.create(
            user_id=user_id,
            car_id=car_id,
            passport_data=passport_data,
            rental_start=rental_start,
            rental_end=rental_end,
            total_price=total_price,
            status="pending"
        )

        self.car_dao.update_status(car_id, "reserved")

        return order

    def get_user_orders(self, user_id: int):
        return self.order_dao.get_by_user_id(user_id)

    def get_order(self, order_id: int):
        return self.order_dao.get_by_id(order_id)

    def pay_order(self, order_id: int):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise ValueError("Order not found")

        if order["status"] not in ["approved", "paid"]:
            raise ValueError("Only approved orders can be paid")

        existing_payments = self.payment_dao.get_by_order_id(order_id)
        if existing_payments:
            return existing_payments[0]

        payment = self.payment_dao.create(
            order_id=order_id,
            amount=order["total_price"],
            payment_method="card",
            payment_status="paid"
        )

        self.order_dao.update_status(order_id, "paid")
        self.car_dao.update_status(order["car_id"], "rented")

        return payment