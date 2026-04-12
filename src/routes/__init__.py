from src.routes.indexRoutes import register_index_routes
from src.routes.authRoutes import register_auth_routes
from src.routes.carRoutes import register_car_routes
from src.routes.orderRoutes import register_order_routes
from src.routes.adminRoutes import register_admin_routes
from src.routes.damageRoutes import register_damage_routes

__all__ = [
    "register_index_routes",
    "register_auth_routes",
    "register_car_routes",
    "register_order_routes",
    "register_admin_routes",
    "register_damage_routes"
]