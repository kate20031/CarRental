from src.dao.baseDAO import BaseDAO


class ReturnDAO(BaseDAO):
    def count_pending(self) -> int:
        query = """
                SELECT COUNT(*) AS count
                FROM returns r
                    JOIN orders o \
                ON o.id = r.order_id
                WHERE o.order_status = 'approved' \
                """
        result = self.fetchone(query)
        return result["count"] if result else 0

    def find_all(self) -> list[dict]:
        query = """
                SELECT r.id, r.order_id, r.returned_at, r.fuel_level, r.mileage, r.notes
                FROM returns r
                ORDER BY r.id DESC \
                """
        return self.fetchall(query)