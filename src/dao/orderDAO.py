from src.dao.baseDAO import BaseDAO


class OrderDAO(BaseDAO):

    def count_by_status(self, status: str) -> int:
        query = "SELECT COUNT(*) AS count FROM orders WHERE order_status = %s"
        result = self.fetchone(query, (status,))
        return result["count"] if result else 0


    def find_latest(self, limit: int = 5) -> list[dict]:
        query = """
            SELECT o.id,
                   o.car_id,
                   o.client_full_name,
                   u.username,
                   u.passport_data,
                   c.brand,
                   c.model,
                   c.plate_number,
                   o.rent_start,
                   o.rent_end,
                   o.total_amount,
                   o.order_status,
                   o.payment_status,
                   o.rejection_reason
            FROM orders o
            JOIN users u ON u.id = o.user_id
            JOIN cars c ON c.id = o.car_id
            ORDER BY o.id DESC
            LIMIT %s
        """
        return self.fetchall(query, (limit,))


    def find_active_by_user(self, user_id: int) -> list[dict]:
        query = """
            SELECT o.id,
                   o.order_status,
                   o.payment_status,
                   o.rent_start,
                   o.rent_end,
                   o.total_amount,
                   c.brand,
                   c.model,
                   c.plate_number
            FROM orders o
            JOIN cars c ON c.id = o.car_id
            WHERE o.user_id = %s
              AND o.order_status IN ('pending', 'approved', 'active')
            ORDER BY o.id DESC
        """
        return self.fetchall(query, (user_id,))


    def find_by_user(self, user_id):
        query = """
            SELECT o.*,
                   c.brand,
                   c.model,
                   c.plate_number
            FROM orders o
            JOIN cars c ON c.id = o.car_id
            WHERE o.user_id = %s
            ORDER BY o.id DESC
        """
        return self.fetchall(query, (user_id,))


    def get_by_id(self, order_id):
        query = "SELECT * FROM orders WHERE id = %s"
        return self.fetchone(query, (order_id,))


    def create(self, user_id, car_id, full_name, passport_data, rent_start, rent_end, total):
        query = """
            INSERT INTO orders (
                user_id,
                car_id,
                client_full_name,
                passport_data,
                rent_start,
                rent_end,
                total_amount,
                order_status,
                payment_status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'pending', 'unpaid')
        """
        self.execute(query, (
            user_id,
            car_id,
            full_name,
            passport_data,
            rent_start,
            rent_end,
            total
        ))


    def find_conflicts(self, car_id, start, end, exclude_id=None):
        query = """
            SELECT *
            FROM orders
            WHERE car_id = %s
              AND order_status IN ('approved', 'active')
              AND (
                    rent_start <= %s
                AND rent_end >= %s
              )
        """

        params = [car_id, end, start]

        if exclude_id is not None:
            query += " AND id != %s"
            params.append(exclude_id)

        return self.fetchall(query, tuple(params))


    def update_status(self, order_id, status, reason=None):
        if reason:
            query = """
                UPDATE orders
                SET order_status = %s,
                    rejection_reason = %s
                WHERE id = %s
            """
            self.execute(query, (status, reason, order_id))
        else:
            query = """
                UPDATE orders
                SET order_status = %s
                WHERE id = %s
            """
            self.execute(query, (status, order_id))


    def mark_as_paid(self, order_id):
        query = """
            UPDATE orders
            SET payment_status = 'paid'
            WHERE id = %s
        """
        self.execute(query, (order_id,))

    def find_active_orders_for_return(self):
        query = """
                SELECT o.id,
                       o.user_id,
                       u.username,
                       o.client_full_name,
                       c.brand,
                       c.model,
                       c.plate_number,
                       o.rent_start,
                       o.rent_end
                FROM orders o
                         JOIN users u ON u.id = o.user_id
                         JOIN cars c ON c.id = o.car_id
                WHERE o.order_status = 'active'
                ORDER BY o.id DESC \
                """
        return self.fetchall(query)