class AdminService:

    def __init__(self, car_dao, order_dao, return_dao, damage_invoice_dao):
        self.car_dao = car_dao
        self.order_dao = order_dao
        self.return_dao = return_dao
        self.damage_invoice_dao = damage_invoice_dao


    def get_dashboard_stats(self) -> dict:
        return {
            "total_cars": self.car_dao.count_all(),
            "available_cars": self.car_dao.count_available(),
            "rented_cars": self.car_dao.count_rented(),
            "pending_orders": self.order_dao.count_by_status("pending"),
            "pending_returns": self.return_dao.count_pending(),
            "unpaid_damage_invoices": self.damage_invoice_dao.count_unpaid(),
        }


    def get_latest_orders(self, limit: int = 5) -> list[dict]:
        return self.order_dao.find_latest(limit=limit)


    def get_all_orders(self) -> list[dict]:
        return self.order_dao.find_latest(limit=100)


    def approve_order(self, order_id):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise Exception("Замовлення не знайдено")

        conflicts = self.order_dao.find_conflicts(
            order["car_id"],
            order["rent_start"],
            order["rent_end"],
            exclude_id=order_id
        )

        if conflicts:
            raise Exception("Авто вже зайняте на цей період")

        self.order_dao.update_status(order_id, "approved")
        self.car_dao.set_unavailable(order["car_id"])


    def reject_order(self, order_id, reason):
        self.order_dao.update_status(order_id, "rejected", reason)


    def mark_as_paid(self, order_id):
        self.order_dao.update_status(order_id, "paid")


    def start_rent(self, order_id):
        self.order_dao.update_status(order_id, "active")


    def complete_order(self, order_id):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise Exception("Замовлення не знайдено")

        self.order_dao.update_status(order_id, "completed")
        self.car_dao.set_available(order["car_id"])


    def get_returns(self) -> list[dict]:
        return self.return_dao.find_all()

    def register_return(self, order_id, fuel_level, mileage, notes):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise Exception("Замовлення не знайдено")

        if order["payment_status"] != "paid":
            raise Exception("Замовлення не оплачене")

        self.return_dao.create(order_id, fuel_level, mileage, notes)
        self.complete_order(order_id)

    def get_orders_for_return(self):
        return self.order_dao.find_active_orders_for_return()

    def get_damages(self) -> list[dict]:
        return self.damage_invoice_dao.find_all()


    def create_damage_invoice(self, order_id, description, cost):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise Exception("Замовлення не знайдено")

        self.damage_invoice_dao.create(order_id, description, cost)


    def get_orders_for_damages(self):
        return self.order_dao.find_active_orders_for_return()

    def pay_damage_invoice(self, invoice_id):
        invoice = self.damage_invoice_dao.get_by_id(invoice_id)

        if not invoice:
            raise Exception("Рахунок не знайдено")

        if invoice["invoice_status"] == "paid":
            raise Exception("Вже оплачено")

        self.damage_invoice_dao.mark_as_paid(invoice_id)