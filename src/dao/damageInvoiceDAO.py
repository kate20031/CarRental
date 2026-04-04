from src.dao.baseDAO import BaseDAO


class DamageInvoiceDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT
                di.id,
                di.order_id,
                di.description,
                di.repair_cost,
                di.invoice_status,
                di.issued_at,
                u.full_name AS user_full_name,
                c.brand,
                c.model,
                c.plate_number
            FROM damage_invoices di
            JOIN orders o ON di.order_id = o.id
            JOIN users u ON o.user_id = u.id
            JOIN cars c ON o.car_id = c.id
            ORDER BY di.issued_at DESC
        """
        return self.fetch_all(query)

    def get_by_id(self, invoice_id: int):
        query = """
            SELECT id, order_id, description, repair_cost, invoice_status, issued_at
            FROM damage_invoices
            WHERE id = %s
        """
        return self.fetch_one(query, (invoice_id,))

    def get_by_order_id(self, order_id: int):
        query = """
            SELECT id, order_id, description, repair_cost, invoice_status, issued_at
            FROM damage_invoices
            WHERE order_id = %s
            ORDER BY issued_at DESC
        """
        return self.fetch_all(query, (order_id,))

    def create(self, order_id: int, description: str,
               repair_cost: float, invoice_status: str = "unpaid"):
        query = """
            INSERT INTO damage_invoices (order_id, description, repair_cost, invoice_status)
            VALUES (%s, %s, %s, %s)
            RETURNING id, order_id, description, repair_cost, invoice_status, issued_at
        """
        return self.fetch_one(query, (order_id, description, repair_cost, invoice_status))

    def update_status(self, invoice_id: int, invoice_status: str):
        query = """
            UPDATE damage_invoices
            SET invoice_status = %s
            WHERE id = %s
        """
        return self.execute(query, (invoice_status, invoice_id))

    def update(self, invoice_id: int, description: str, repair_cost: float):
        query = """
            UPDATE damage_invoices
            SET description = %s,
                repair_cost = %s
            WHERE id = %s
        """
        return self.execute(query, (description, repair_cost, invoice_id))

    def delete(self, invoice_id: int):
        query = """
            DELETE FROM damage_invoices
            WHERE id = %s
        """
        return self.execute(query, (invoice_id,))