from src.dao.baseDAO import BaseDAO


class ReturnDAO(BaseDAO):

    def count_pending(self) -> int:
        query = """
            SELECT COUNT(*) AS count
            FROM orders
            WHERE order_status = 'active'
        """
        result = self.fetchone(query)
        return result["count"] if result else 0


    def find_all(self) -> list[dict]:
        query = """
            SELECT
                r.id,
                r.order_id,
                o.client_full_name AS user_full_name,
                c.brand,
                c.model,
                c.plate_number,
                r.returned_at,
                r.fuel_level,
                r.mileage,
                r.notes
            FROM returns r
            JOIN orders o ON o.id = r.order_id
            JOIN cars c ON c.id = o.car_id
            ORDER BY r.id DESC
        """
        return self.fetchall(query)


    def exists_by_order(self, order_id):
        query = "SELECT id FROM returns WHERE order_id = %s"
        return self.fetchone(query, (order_id,))

    def create(self, order_id, fuel_level, mileage, notes):
        query = """
                INSERT INTO returns (order_id, \
                                     fuel_level, \
                                     mileage, \
                                     notes)
                VALUES (%s, %s, %s, %s) \
                """

        self.execute(query, (
            order_id,
            fuel_level,
            mileage,
            notes
        ))