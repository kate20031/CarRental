from src.core.mvc.controllerBase import ControllerBase
from src.services.carService import CarService
from src.core.logger.logger import logger


class CarController(ControllerBase):

    def __init__(self):
        super().__init__()
        self.car_service = CarService()

    def list(self, request):
        cars = self.car_service.get_available_cars()

        return self.render("cars/index.html", {
            "cars": cars,
            "user": request.get("user")
        })

    def create_page(self, request):
        return self.render("cars/create.html", {
            "user": request.get("user")
        })

    def create(self, request):
        data = request.get("data", {})

        self.car_service.create_car(
            data.get("brand"),
            data.get("model"),
            int(data.get("manufacture_year")),
            data.get("plate_number"),
            data.get("color"),
            float(data.get("price_per_day")),
            data.get("image_url")
        )

        logger.info("New car created")

        return self.redirect("/cars")

    def edit_page(self, request):
        car_id = int(request.get("query", {}).get("id"))
        car = self.car_service.get_car(car_id)

        return self.render("cars/edit.html", {
            "car": car,
            "user": request.get("user")
        })

    def edit(self, request):
        data = request.get("data", {})

        self.car_service.update_car(
            int(data.get("id")),
            data.get("brand"),
            data.get("model"),
            int(data.get("manufacture_year")),
            data.get("plate_number"),
            data.get("color"),
            float(data.get("price_per_day")),
            data.get("status"),
            data.get("image_url")
        )

        logger.info(f"Car {data.get('id')} updated")

        return self.redirect("/cars")

    def delete(self, request):
        car_id = int(request.get("data", {}).get("id"))

        self.car_service.delete_car(car_id)

        logger.info(f"Car {car_id} deleted")

        return self.redirect("/cars")