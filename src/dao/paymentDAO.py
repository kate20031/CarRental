from src.dao.baseDAO import BaseDAO


class PaymentDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT id, order_id, amount, payment_method, payment_status, paid_at
            FROM payments
            ORDER BY paid_at DESC
        """
        return self.fetch_all(query)

    def get_by_id(self, payment_id: int):
        query = """
            SELECT id, order_id, amount, payment_method, payment_status, paid_at
            FROM payments
            WHERE id = %s
        """
        return self.fetch_one(query, (payment_id,))

    def get_by_order_id(self, order_id: int):
        query = """
            SELECT id, order_id, amount, payment_method, payment_status, paid_at
            FROM payments
            WHERE order_id = %s
            ORDER BY paid_at DESC
        """
        return self.fetch_all(query, (order_id,))

    def create(self, order_id: int, amount: float,
               payment_method: str = "card",
               payment_status: str = "paid"):
        query = """
            INSERT INTO payments (order_id, amount, payment_method, payment_status)
            VALUES (%s, %s, %s, %s)
            RETURNING id, order_id, amount, payment_method, payment_status, paid_at
        """
        return self.fetch_one(query, (order_id, amount, payment_method, payment_status))

    def update_status(self, payment_id: int, payment_status: str):
        query = """
            UPDATE payments
            SET payment_status = %s
            WHERE id = %s
        """
        return self.execute(query, (payment_status, payment_id))

    def delete(self, payment_id: int):
        query = """
            DELETE FROM payments
            WHERE id = %s
        """
        return self.execute(query, (payment_id,))