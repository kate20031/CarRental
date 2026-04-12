from src.core.mvc.viewEngine import ViewEngine
from src.core.auth.sessionManager import SessionManager

from src.middlewares.authMiddleware import AuthMiddleware
from src.middlewares.roleMiddleware import RoleMiddleware

from src.dao.userDAO import UserDAO
from src.dao.carDAO import CarDAO
from src.dao.orderDAO import OrderDAO
from src.dao.returnDAO import ReturnDAO
from src.dao.damageInvoiceDAO import DamageInvoiceDAO

from src.services.authService import AuthService
from src.services.carService import CarService
from src.services.orderService import OrderService
from src.services.adminService import AdminService

from src.controllers.authController import AuthController
from src.controllers.dashboardController import DashboardController

from src.routes.authRoutes import register_auth_routes
from src.routes.indexRoutes import register_index_routes
from src.routes.dashboardRoutes import register_dashboard_routes


def bootstrap(router, logger):
    view_engine = ViewEngine()
    session_manager = SessionManager()

    user_dao = UserDAO()
    car_dao = CarDAO()
    order_dao = OrderDAO()
    return_dao = ReturnDAO()
    damage_invoice_dao = DamageInvoiceDAO()

    auth_service = AuthService(user_dao)
    car_service = CarService(car_dao)
    order_service = OrderService(order_dao)
    admin_service = AdminService(car_dao, order_dao, return_dao, damage_invoice_dao)

    auth_controller = AuthController(auth_service, session_manager, view_engine, logger)
    dashboard_controller = DashboardController(view_engine, car_service, order_service, admin_service)

    auth_middleware = AuthMiddleware(session_manager)
    admin_role_middleware = RoleMiddleware("admin")
    customer_role_middleware = RoleMiddleware("customer")

    register_auth_routes(router, auth_controller)
    register_index_routes(router, dashboard_controller)
    register_dashboard_routes(
        router,
        dashboard_controller,
        auth_middleware,
        admin_role_middleware,
        customer_role_middleware
    )