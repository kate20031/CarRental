class DamageService:

    def __init__(self, damage_invoice_dao):
        self.damage_invoice_dao = damage_invoice_dao

    def pay_invoice(self, invoice_id, user_id):
        invoice = self.damage_invoice_dao.get_by_id(invoice_id)

        if not invoice:
            raise Exception("Invoice not found")

        if invoice["user_id"] != user_id:
            raise Exception("Access denied")

        self.damage_invoice_dao.mark_as_paid(invoice_id)