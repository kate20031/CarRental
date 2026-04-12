class DamageController:

    def __init__(self, damage_service):
        self.damage_service = damage_service

    def pay_damage(self, request):
        data = request.get("data", {})
        user = request.get("user") or request.get("session")

        invoice_id = int(data.get("invoice_id"))

        self.damage_service.pay_invoice(invoice_id, user["id"])

        return {
            "status": 302,
            "headers": {"Location": "/client/dashboard"},
            "body": ""
        }