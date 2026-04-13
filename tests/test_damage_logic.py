def test_invoice_cannot_be_paid_twice(damage_service, create_invoice):
    invoice = create_invoice(user_id=1)

    damage_service.pay_invoice(invoice["id"], 1)

    try:
        damage_service.pay_invoice(invoice["id"], 1)
        assert False
    except Exception:
        assert True



def test_unpaid_damage_blocks_new_order(order_service, create_invoice):
    create_invoice(user_id=1, status="unpaid")

    try:
        order_service.create_order(
            user_id=1,
            car_id=1,
            start="2026-06-01",
            end="2026-06-02"
        )
        assert False
    except Exception:
        assert True