from src.models.baseModel import BaseModel


class PaymentModel(BaseModel):
    def __init__(
        self,
        id=None,
        order_id=None,
        amount=0.0,
        payment_method="card",
        payment_status="paid",
        paid_at=None
    ):
        super().__init__(
            id=id,
            order_id=order_id,
            amount=amount,
            payment_method=payment_method,
            payment_status=payment_status,
            paid_at=paid_at
        )

    def is_paid(self):
        return self.payment_status == "paid"

    def is_failed(self):
        return self.payment_status == "failed"

    def is_refunded(self):
        return self.payment_status == "refunded"