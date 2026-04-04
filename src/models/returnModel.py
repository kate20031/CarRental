from src.models.baseModel import BaseModel


class ReturnModel(BaseModel):
    def __init__(
        self,
        id=None,
        order_id=None,
        returned_at=None,
        fuel_level=None,
        mileage=None,
        notes=None
    ):
        super().__init__(
            id=id,
            order_id=order_id,
            returned_at=returned_at,
            fuel_level=fuel_level,
            mileage=mileage,
            notes=notes
        )