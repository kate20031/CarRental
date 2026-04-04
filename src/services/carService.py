from src.dao.carDAO import CarDAO


class CarService:
    def __init__(self):
        self.car_dao = CarDAO()

    def get_all_cars(self):
        return self.car_dao.get_all()

    def get_available_cars(self):
        return self.car_dao.get_available()

    def get_car(self, car_id: int):
        return self.car_dao.get_by_id(car_id)

    def create_car(
        self,
        brand: str,
        model: str,
        manufacture_year: int,
        plate_number: str,
        color: str,
        price_per_day: float
    ):
        if not brand or not model or not plate_number or not color:
            raise ValueError("All car fields are required")

        if manufacture_year < 1900:
            raise ValueError("Invalid manufacture year")

        if price_per_day < 0:
            raise ValueError("Price per day cannot be negative")

        return self.car_dao.create(
            brand=brand,
            model=model,
            manufacture_year=manufacture_year,
            plate_number=plate_number,
            color=color,
            price_per_day=price_per_day,
            status="available"
        )

    def update_car(
        self,
        car_id: int,
        brand: str,
        model: str,
        manufacture_year: int,
        plate_number: str,
        color: str,
        price_per_day: float,
        status: str
    ):
        if not car_id:
            raise ValueError("Car id is required")

        if not brand or not model or not plate_number or not color:
            raise ValueError("All car fields are required")

        if manufacture_year < 1900:
            raise ValueError("Invalid manufacture year")

        if price_per_day < 0:
            raise ValueError("Price per day cannot be negative")

        allowed_statuses = ["available", "reserved", "rented", "maintenance"]
        if status not in allowed_statuses:
            raise ValueError("Invalid car status")

        return self.car_dao.update(
            car_id=car_id,
            brand=brand,
            model=model,
            manufacture_year=manufacture_year,
            plate_number=plate_number,
            color=color,
            price_per_day=price_per_day,
            status=status
        )

    def update_status(self, car_id: int, status: str):
        allowed_statuses = ["available", "reserved", "rented", "maintenance"]
        if status not in allowed_statuses:
            raise ValueError("Invalid car status")

        return self.car_dao.update_status(car_id, status)

    def delete_car(self, car_id: int):
        return self.car_dao.delete(car_id)