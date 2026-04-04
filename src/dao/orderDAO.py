from src.dao.baseDAO import BaseDAO


class OrderDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT
                o.id,
                o.user_id,
                o.car_id,
                o.passport_data,
                o.rental_start,
                o.rental_end,
                o.total_price,
                o.status,
                o.rejection_reason,
                o.created_at,
                u.full_name AS user_full_name,
                u.username,
                c.brand,
                c.model,
                c.plate_number
            FROM orders o
            JOIN users u ON o.user_id = u.id
            JOIN cars c ON o.car_id = c.id
            ORDER BY o.created_at DESC
        """
        return self.fetch_all(query)

    def get_by_id(self, order_id: int):
        query = """
            SELECT
                o.id,
                o.user_id,
                o.car_id,
                o.passport_data,
                o.rental_start,
                o.rental_end,
                o.total_price,
                o.status,
                o.rejection_reason,
                o.created_at,
                u.full_name AS user_full_name,
                u.username,
                c.brand,
                c.model,
                c.plate_number,
                c.color,
                c.price_per_day
            FROM orders o
            JOIN users u ON o.user_id = u.id
            JOIN cars c ON o.car_id = c.id
            WHERE o.id = %s
        """
        return self.fetch_one(query, (order_id,))

    def get_by_user_id(self, user_id: int):
        query = """
            SELECT
                o.id,
                o.user_id,
                o.car_id,
                o.passport_data,
                o.rental_start,
                o.rental_end,
                o.total_price,
                o.status,
                o.rejection_reason,
                o.created_at,
                c.brand,
                c.model,
                c.plate_number
            FROM orders o
            JOIN cars c ON o.car_id = c.id
            WHERE o.user_id = %s
            ORDER BY o.created_at DESC
        """
        return self.fetch_all(query, (user_id,))

    def create(self, user_id: int, car_id: int, passport_data: str,
               rental_start, rental_end, total_price: float,
               status: str = "pending"):
        query = """
            INSERT INTO orders (
                user_id, car_id, passport_data, rental_start, rental_end, total_price, status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id, user_id, car_id, passport_data, rental_start,
                      rental_end, total_price, status, rejection_reason, created_at
        """
        return self.fetch_one(
            query,
            (user_id, car_id, passport_data, rental_start, rental_end, total_price, status)
        )

    def approve(self, order_id: int):
        query = """
            UPDATE orders
            SET status = 'approved',
                rejection_reason = NULL
            WHERE id = %s
        """
        return self.execute(query, (order_id,))

    def reject(self, order_id: int, reason: str):
        query = """
            UPDATE orders
            SET status = 'rejected',
                rejection_reason = %s
            WHERE id = %s
        """
        return self.execute(query, (reason, order_id))

    def update_status(self, order_id: int, status: str):
        query = """
            UPDATE orders
            SET status = %s
            WHERE id = %s
        """
        return self.execute(query, (status, order_id))

    def delete(self, order_id: int):
        query = """
            DELETE FROM orders
            WHERE id = %s
        """
        return self.execute(query, (order_id,))