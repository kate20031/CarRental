from src.dao.baseDAO import BaseDAO


class ReturnDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT
                r.id,
                r.order_id,
                r.returned_at,
                r.fuel_level,
                r.mileage,
                r.notes,
                o.user_id,
                o.car_id,
                c.brand,
                c.model,
                c.plate_number,
                u.full_name AS user_full_name
            FROM returns r
            JOIN orders o ON r.order_id = o.id
            JOIN cars c ON o.car_id = c.id
            JOIN users u ON o.user_id = u.id
            ORDER BY r.returned_at DESC
        """
        return self.fetch_all(query)

    def get_by_id(self, return_id: int):
        query = """
            SELECT id, order_id, returned_at, fuel_level, mileage, notes
            FROM returns
            WHERE id = %s
        """
        return self.fetch_one(query, (return_id,))

    def get_by_order_id(self, order_id: int):
        query = """
            SELECT id, order_id, returned_at, fuel_level, mileage, notes
            FROM returns
            WHERE order_id = %s
        """
        return self.fetch_one(query, (order_id,))

    def create(self, order_id: int, fuel_level: str = None,
               mileage: int = None, notes: str = None):
        query = """
            INSERT INTO returns (order_id, fuel_level, mileage, notes)
            VALUES (%s, %s, %s, %s)
            RETURNING id, order_id, returned_at, fuel_level, mileage, notes
        """
        return self.fetch_one(query, (order_id, fuel_level, mileage, notes))

    def update(self, return_id: int, fuel_level: str, mileage: int, notes: str):
        query = """
            UPDATE returns
            SET fuel_level = %s,
                mileage = %s,
                notes = %s
            WHERE id = %s
        """
        return self.execute(query, (fuel_level, mileage, notes, return_id))

    def delete(self, return_id: int):
        query = """
            DELETE FROM returns
            WHERE id = %s
        """
        return self.execute(query, (return_id,))