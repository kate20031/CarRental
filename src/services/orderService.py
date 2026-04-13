from datetime import datetime


class OrderService:

    def __init__(self, order_dao, car_dao, damage_dao=None):
        self.order_dao = order_dao
        self.car_dao = car_dao
        self.damage_dao = damage_dao


    # ======================
    # CREATE ORDER
    # ======================
    def create_order(self, user_id, car_id, full_name, passport_data, rent_start, rent_end):

        # 🔥 перетворення дат (якщо приходять як строки)
        if isinstance(rent_start, str):
            rent_start = datetime.strptime(rent_start, "%Y-%m-%d").date()
        if isinstance(rent_end, str):
            rent_end = datetime.strptime(rent_end, "%Y-%m-%d").date()

        if rent_start > rent_end:
            raise Exception("Дата початку не може бути більше дати кінця")

        if self.damage_dao:
            has_unpaid = self.damage_dao.has_unpaid_by_user(user_id)
            if has_unpaid:
                raise Exception("Є неоплачені пошкодження")

        conflicts = self.order_dao.find_conflicts(car_id, rent_start, rent_end)
        if conflicts:
            raise Exception("Авто вже зайняте на ці дати")

        car = self.car_dao.get_by_id(car_id)
        if not car:
            raise Exception("Авто не знайдено")

        days = (rent_end - rent_start).days + 1
        total = days * car["price_per_day"]

        self.order_dao.create(
            user_id,
            car_id,
            full_name,
            passport_data,
            rent_start,
            rent_end,
            total
        )


    # ======================
    # USER ORDERS
    # ======================
    def get_active_orders_by_user(self, user_id):
        return self.order_dao.find_active_by_user(user_id)


    def get_user_orders(self, user_id):
        return self.order_dao.find_by_user(user_id)


    # ======================
    # PAYMENT
    # ======================
    def pay_order(self, order_id):
        order = self.order_dao.get_by_id(order_id)

        if not order:
            raise Exception("Замовлення не знайдено")

        if order["payment_status"] == "paid":
            raise Exception("Вже оплачено")

        if order["order_status"] != "approved":
            raise Exception("Можна оплатити тільки підтверджене замовлення")

        self.order_dao.mark_as_paid(order_id)
        self.order_dao.update_status(order_id, "active")