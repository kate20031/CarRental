from src.models.baseModel import BaseModel


class DamageInvoiceModel(BaseModel):
    def __init__(
        self,
        id=None,
        order_id=None,
        description=None,
        repair_cost=0.0,
        invoice_status="unpaid",
        issued_at=None
    ):
        super().__init__(
            id=id,
            order_id=order_id,
            description=description,
            repair_cost=repair_cost,
            invoice_status=invoice_status,
            issued_at=issued_at
        )

    def is_unpaid(self):
        return self.invoice_status == "unpaid"

    def is_paid(self):
        return self.invoice_status == "paid"

    def is_cancelled(self):
        return self.invoice_status == "cancelled"