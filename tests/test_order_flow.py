def test_double_approve_conflict(admin_service, create_order):
    o1 = create_order(car_id=1, start="2026-05-01", end="2026-05-10")
    o2 = create_order(car_id=1, start="2026-05-05", end="2026-05-12")

    admin_service.approve_order(o1["id"])

    try:
        admin_service.approve_order(o2["id"])
        assert False
    except Exception as e:
        assert "зайняте" in str(e)



def test_double_approve_conflict(admin_service, create_order):
    o1 = create_order(car_id=1, start="2026-05-01", end="2026-05-10")
    o2 = create_order(car_id=1, start="2026-05-05", end="2026-05-12")

    admin_service.approve_order(o1["id"])

    try:
        admin_service.approve_order(o2["id"])
        assert False
    except Exception as e:
        assert "зайняте" in str(e)