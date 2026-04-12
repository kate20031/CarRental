from src.dao.baseDAO import BaseDAO


class DamageInvoiceDAO(BaseDAO):
    def count_unpaid(self) -> int:
        query = """
            SELECT COUNT(*) AS count
            FROM damage_invoices
            WHERE invoice_status = 'unpaid'
        """
        result = self.fetchone(query)
        return result["count"] if result else 0

    def find_all(self):
        query = """
                SELECT d.id, \
                       d.order_id, \
                       d.description, \
                       d.repair_cost, \
                       d.invoice_status, \
                       d.issued_at, \

                       u.full_name AS user_full_name, \
                       u.username, \

                       c.brand, \
                       c.model, \
                       c.plate_number

                FROM damage_invoices d
                         JOIN orders o ON o.id = d.order_id
                         JOIN users u ON u.id = o.user_id
                         JOIN cars c ON c.id = o.car_id
                WHERE o.order_status = 'active'
                ORDER BY d.id DESC \
                """
        return self.fetchall(query)


    def create(self, order_id, description, cost):
        query = """
                INSERT INTO damage_invoices (order_id, description, repair_cost)
                VALUES (%s, %s, %s) \
                """
        self.execute(query, (order_id, description, cost))

    def mark_as_paid(self, invoice_id):
        query = """
                UPDATE damage_invoices
                SET invoice_status = 'paid'
                WHERE id = %s \
                """
        self.execute(query, (invoice_id,))

    def find_by_user(self, user_id):
        query = """
                SELECT d.id,
                       d.order_id,
                       d.description,
                       d.repair_cost,
                       d.invoice_status,
                       d.issued_at
                FROM damage_invoices d
                         JOIN orders o ON o.id = d.order_id
                WHERE o.user_id = %s
                ORDER BY d.id DESC \
                """
        return self.fetchall(query, (user_id,))

    def pay_invoice(self, invoice_id):
        self.damage_invoice_dao.mark_as_paid(invoice_id)

    def get_by_id(self, invoice_id):
        query = """
                SELECT d.id,
                       d.order_id,
                       o.user_id
                FROM damage_invoices d
                         JOIN orders o ON o.id = d.order_id
                WHERE d.id = %s \
                """
        return self.fetchone(query, (invoice_id,))