# Módulo de vistas

from .login_view import LoginView
from .main_window import MainWindow
from .usuario_view import UsuarioView
from .cliente_view import ClienteView
from .chofer_view import ChoferView
from .vehiculo_view import VehiculoView
from .ruta_view import RutaView
from .asiento_view import AsientoView
from .viaje_view import ViajeView
from .venta_view import VentaView
from .cancelacion_view import CancelacionView
from .dashboard_view import DashboardView
from .reporte_ventas_view import ReporteVentasView
from .reporte_vendedores_view import ReporteVendedoresView

__all__ = [
    'LoginView',
    'MainWindow',
    'UsuarioView',
    'ClienteView',
    'ChoferView',
    'VehiculoView',
    'RutaView',
    'AsientoView',
    'ViajeView',
    'VentaView',
    'CancelacionView',
    'DashboardView',
    'ReporteVentasView',
    'ReporteVendedoresView'
]
