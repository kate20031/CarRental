class CarService:
    def __init__(self, car_dao):
        self.car_dao = car_dao

    def get_available_cars(self, limit: int = 5) -> list[dict]:
        return self.car_dao.find_available(limit=limit)