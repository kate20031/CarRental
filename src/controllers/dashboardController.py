from src.core.mvc.controllerBase import ControllerBase


class DashboardController(ControllerBase):

    def __init__(self):
        super().__init__()

    def index(self, request):
        user = request.get("user")

        return self.render("dashboard.html", {
            "user": user
        })