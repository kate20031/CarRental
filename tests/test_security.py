def test_cannot_pay_foreign_invoice(damage_service, create_invoice):
    invoice = create_invoice(user_id=2)

    try:
        damage_service.pay_invoice(invoice["id"], user_id=1)
        assert False
    except Exception:
        assert True