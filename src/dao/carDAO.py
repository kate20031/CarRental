from src.dao.baseDAO import BaseDAO


class CarDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT id, brand, model, manufacture_year, plate_number, color,
                   price_per_day, status, created_at
            FROM cars
            ORDER BY brand, model
        """
        return self.fetch_all(query)

    def get_available(self):
        query = """
            SELECT id, brand, model, manufacture_year, plate_number, color,
                   price_per_day, status, created_at
            FROM cars
            WHERE status = 'available'
            ORDER BY brand, model
        """
        return self.fetch_all(query)

    def get_by_id(self, car_id: int):
        query = """
            SELECT id, brand, model, manufacture_year, plate_number, color,
                   price_per_day, status, created_at
            FROM cars
            WHERE id = %s
        """
        return self.fetch_one(query, (car_id,))

    def create(self, brand: str, model: str, manufacture_year: int,
               plate_number: str, color: str, price_per_day: float,
               status: str = "available"):
        query = """
            INSERT INTO cars (
                brand, model, manufacture_year, plate_number, color, price_per_day, status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id, brand, model, manufacture_year, plate_number,
                      color, price_per_day, status, created_at
        """
        return self.fetch_one(
            query,
            (brand, model, manufacture_year, plate_number, color, price_per_day, status)
        )

    def update(self, car_id: int, brand: str, model: str, manufacture_year: int,
               plate_number: str, color: str, price_per_day: float, status: str):
        query = """
            UPDATE cars
            SET brand = %s,
                model = %s,
                manufacture_year = %s,
                plate_number = %s,
                color = %s,
                price_per_day = %s,
                status = %s
            WHERE id = %s
        """
        return self.execute(
            query,
            (brand, model, manufacture_year, plate_number, color, price_per_day, status, car_id)
        )

    def update_status(self, car_id: int, status: str):
        query = """
            UPDATE cars
            SET status = %s
            WHERE id = %s
        """
        return self.execute(query, (status, car_id))

    def delete(self, car_id: int):
        query = """
            DELETE FROM cars
            WHERE id = %s
        """
        return self.execute(query, (car_id,))