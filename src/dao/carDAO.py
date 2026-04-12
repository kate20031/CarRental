from src.dao.baseDAO import BaseDAO


class CarDAO(BaseDAO):
    def count_all(self) -> int:
        query = "SELECT COUNT(*) AS count FROM cars"
        result = self.fetchone(query)
        return result["count"] if result else 0

    def count_by_status(self, status: str) -> int:
        query = "SELECT COUNT(*) AS count FROM cars WHERE is_available = %s"
        result = self.fetchone(query, (status,))
        return result["count"] if result else 0

    def find_available(self, limit: int = 5) -> list[dict]:
        query = """
                SELECT id,
                       brand,
                       model,
                       price_per_day
                FROM cars
                WHERE is_available = TRUE
                ORDER BY id DESC
                    LIMIT %s \
                """
        return self.fetchall(query, (limit,))


    def count_available(self) -> int:
        query = "SELECT COUNT(*) AS count FROM cars WHERE is_available = TRUE"
        result = self.fetchone(query)
        return result["count"] if result else 0

    def count_rented(self) -> int:
        query = "SELECT COUNT(*) AS count FROM cars WHERE is_available = FALSE"
        result = self.fetchone(query)
        return result["count"] if result else 0

    def get_by_id(self, car_id: int):
        query = "SELECT * FROM cars WHERE id = %s"
        return self.fetchone(query, (car_id,))

    def set_unavailable(self, car_id):
        query = "UPDATE cars SET is_available = FALSE WHERE id = %s"
        self.execute(query, (car_id,))

    def set_available(self, car_id):
        query = "UPDATE cars SET is_available = TRUE WHERE id = %s"
        self.execute(query, (car_id,))