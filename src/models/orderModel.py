from src.models.baseModel import BaseModel
from datetime import datetime


class OrderModel(BaseModel):
    def __init__(
        self,
        id=None,
        user_id=None,
        car_id=None,
        passport_data=None,
        rental_start=None,
        rental_end=None,
        total_price=0.0,
        status="pending",
        rejection_reason=None,
        created_at=None
    ):
        super().__init__(
            id=id,
            user_id=user_id,
            car_id=car_id,
            passport_data=passport_data,
            rental_start=rental_start,
            rental_end=rental_end,
            total_price=total_price,
            status=status,
            rejection_reason=rejection_reason,
            created_at=created_at
        )

    def rental_days(self):
        if not self.rental_start or not self.rental_end:
            return 0

        if isinstance(self.rental_start, str):
            start_date = datetime.strptime(self.rental_start, "%Y-%m-%d").date()
        else:
            start_date = self.rental_start

        if isinstance(self.rental_end, str):
            end_date = datetime.strptime(self.rental_end, "%Y-%m-%d").date()
        else:
            end_date = self.rental_end

        return (end_date - start_date).days + 1

    def is_pending(self):
        return self.status == "pending"

    def is_approved(self):
        return self.status == "approved"

    def is_rejected(self):
        return self.status == "rejected"

    def is_paid(self):
        return self.status == "paid"

    def is_active(self):
        return self.status == "active"

    def is_returned(self):
        return self.status == "returned"

    def is_closed(self):
        return self.status == "closed"