import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest

from src.services.adminService import AdminService
from src.services.orderService import OrderService
from src.services.damageService import DamageService


class FakeDAO:
    def __init__(self):
        self.storage = {}

    def save(self, obj):
        self.storage[obj["id"]] = obj

    def get_by_id(self, id):
        return self.storage.get(id)

    def find_conflicts(self, car_id, start, end, exclude_id=None):
        conflicts = []

        for order in self.storage.values():
            if order["id"] == exclude_id:
                continue

            if order["car_id"] != car_id:
                continue

            # тільки підтверджені/активні
            if order["order_status"] not in ["approved", "active"]:
                continue

            # перевірка перетину дат
            if not (end < order["rent_start"] or start > order["rent_end"]):
                conflicts.append(order)

        return conflicts

    def update_status(self, order_id, status, *args):
        if order_id in self.storage:
            self.storage[order_id]["order_status"] = status

    def set_available(self, car_id):
        pass

    def set_unavailable(self, car_id):
        pass

    def mark_as_paid(self, *args):
        pass

    def save(self, obj):
        self.storage[obj["id"]] = obj

# ====== SERVICES ======

@pytest.fixture
def order_dao():
    return FakeDAO()

@pytest.fixture
def car_dao():
    return FakeDAO()

@pytest.fixture
def return_dao():
    return FakeDAO()

@pytest.fixture
def damage_invoice_dao():
    return FakeDAO()


@pytest.fixture
def admin_service(car_dao, order_dao, return_dao, damage_invoice_dao):
    return AdminService(car_dao, order_dao, return_dao, damage_invoice_dao)


@pytest.fixture
def order_service(order_dao, car_dao):
    return OrderService(order_dao, car_dao)


@pytest.fixture
def damage_service(damage_invoice_dao, order_dao):
    return DamageService(damage_invoice_dao, order_dao)


# ====== HELPERS ======

@pytest.fixture
def create_order(order_dao):
    counter = {"id": 1}

    def _create(
        car_id=1,
        user_id=1,
        start="2026-01-01",
        end="2026-01-02",
        status="pending"
    ):
        order = {
            "id": counter["id"],
            "car_id": car_id,
            "user_id": user_id,
            "rent_start": start,
            "rent_end": end,
            "order_status": status
        }

        order_dao.save(order)
        counter["id"] += 1
        return order

    return _create


@pytest.fixture
def create_invoice(damage_invoice_dao):
    def _create(id=1, user_id=1, status="unpaid"):
        invoice = {
            "id": id,
            "order_id": 1,
            "user_id": user_id,
            "invoice_status": status
        }
        damage_invoice_dao.save(invoice)
        return invoice
    return _create

@pytest.fixture
def damage_dao():
    return FakeDAO()