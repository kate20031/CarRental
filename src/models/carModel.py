from src.models.baseModel import BaseModel


class CarModel(BaseModel):
    def __init__(
        self,
        id=None,
        brand=None,
        model=None,
        manufacture_year=None,
        plate_number=None,
        color=None,
        price_per_day=0.0,
        status="available",
        created_at=None
    ):
        super().__init__(
            id=id,
            brand=brand,
            model=model,
            manufacture_year=manufacture_year,
            plate_number=plate_number,
            color=color,
            price_per_day=price_per_day,
            status=status,
            created_at=created_at
        )

    def is_available(self):
        return self.status == "available"

    def is_reserved(self):
        return self.status == "reserved"

    def is_rented(self):
        return self.status == "rented"

    def is_on_maintenance(self):
        return self.status == "maintenance"