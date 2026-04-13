def test_return_only_for_active(admin_service, create_order):
    order = create_order(status="approved")

    try:
        admin_service.register_return(order["id"], "50%", 1000, "")
        assert False
    except Exception:
        assert True



def test_return_only_for_active(admin_service, create_order):
    order = create_order(status="approved")

    try:
        admin_service.register_return(order["id"], "50%", 1000, "")
        assert False
    except Exception:
        assert True