from src.dao.orderDAO import OrderDAO
from src.dao.carDAO import CarDAO
from src.dao.returnDAO import ReturnDAO
from src.dao.damageInvoiceDAO import DamageInvoiceDAO


class AdminService:
    def __init__(self):
        self.order_dao = OrderDAO()
        self.car_dao = CarDAO()
        self.return_dao = ReturnDAO()
        self.damage_invoice_dao = DamageInvoiceDAO()

    def get_all_orders(self):
        return self.order_dao.get_all()

    def approve_order(self, order_id: int):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise ValueError("Order not found")

        if order["status"] != "pending":
            raise ValueError("Only pending orders can be approved")

        return self.order_dao.approve(order_id)

    def reject_order(self, order_id: int, reason: str):
        if not reason:
            raise ValueError("Rejection reason is required")

        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise ValueError("Order not found")

        if order["status"] != "pending":
            raise ValueError("Only pending orders can be rejected")

        result = self.order_dao.reject(order_id, reason)
        self.car_dao.update_status(order["car_id"], "available")

        return result

    def get_returns(self):
        return self.return_dao.get_all()

    def register_return(
        self,
        order_id: int,
        notes: str = None,
        fuel_level: str = None,
        mileage: int = None
    ):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise ValueError("Order not found")

        if order["status"] not in ["paid", "active", "returned"]:
            raise ValueError("This order cannot be returned")

        existing_return = self.return_dao.get_by_order_id(order_id)
        if existing_return:
            return existing_return

        created_return = self.return_dao.create(
            order_id=order_id,
            fuel_level=fuel_level,
            mileage=mileage,
            notes=notes
        )

        self.order_dao.update_status(order_id, "returned")
        self.car_dao.update_status(order["car_id"], "available")

        return created_return

    def get_damages(self):
        return self.damage_invoice_dao.get_all()

    def create_damage_invoice(self, order_id: int, description: str, repair_cost: float):
        if not description:
            raise ValueError("Damage description is required")

        if repair_cost < 0:
            raise ValueError("Repair cost cannot be negative")

        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise ValueError("Order not found")

        invoice = self.damage_invoice_dao.create(
            order_id=order_id,
            description=description,
            repair_cost=repair_cost,
            invoice_status="unpaid"
        )

        return invoice