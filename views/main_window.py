"""
Ventana Principal
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QMessageBox, QMenuBar, QMenu
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QAction
from controllers.usuario_controller import UsuarioController


class MainWindow(QMainWindow):
    """Ventana principal del sistema"""

    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.inicializar_ui()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Copacabana - Sistema de Gestión de Pasajes")
        self.setMinimumSize(1200, 700)
        self.centrar_ventana()

        # Crear barra de menú
        self._crear_menu()

        # Widget central
        self._crear_widget_central()

        self.showMaximized()

    def _crear_menu(self):
        """Crea la barra de menú según el rol del usuario"""
        menubar = self.menuBar()

        # Menú Archivo
        menu_archivo = menubar.addMenu("Archivo")

        accion_salir = QAction("Salir", self)
        accion_salir.triggered.connect(self._salir)
        menu_archivo.addAction(accion_salir)

        # Menús según rol
        if self.usuario.rol == 'Administrador':
            self._crear_menu_administrador(menubar)
        else:
            self._crear_menu_vendedor(menubar)

        # Menú Ayuda
        menu_ayuda = menubar.addMenu("Ayuda")
        accion_acerca = QAction("Acerca de", self)
        accion_acerca.triggered.connect(self._mostrar_acerca_de)
        menu_ayuda.addAction(accion_acerca)

    def _crear_menu_administrador(self, menubar):
        """Crea menús para el rol Administrador"""

        # Menú Usuarios
        menu_usuarios = menubar.addMenu("Usuarios")
        accion_gestionar_usuarios = QAction("Gestionar Usuarios", self)
        accion_gestionar_usuarios.triggered.connect(self._abrir_gestion_usuarios)
        menu_usuarios.addAction(accion_gestionar_usuarios)

        # Menú Clientes
        menu_clientes = menubar.addMenu("Clientes")
        accion_gestionar_clientes = QAction("Gestionar Clientes", self)
        accion_gestionar_clientes.triggered.connect(self._abrir_gestion_clientes)
        menu_clientes.addAction(accion_gestionar_clientes)

        # Menú Planificación
        menu_planificacion = menubar.addMenu("Planificación")
        accion_choferes = QAction("Choferes", self)
        accion_choferes.triggered.connect(self._abrir_gestion_choferes)
        accion_vehiculos = QAction("Vehículos", self)
        accion_vehiculos.triggered.connect(self._abrir_gestion_vehiculos)
        accion_rutas = QAction("Rutas", self)
        accion_rutas.triggered.connect(self._abrir_gestion_rutas)
        menu_planificacion.addAction(accion_choferes)
        menu_planificacion.addAction(accion_vehiculos)
        menu_planificacion.addAction(accion_rutas)

        # Menú Viajes
        menu_viajes = menubar.addMenu("Viajes")
        accion_programar_viaje = QAction("Programar Viaje", self)
        accion_programar_viaje.triggered.connect(self._abrir_gestion_viajes)
        accion_ver_viajes = QAction("Ver Viajes", self)
        accion_ver_viajes.triggered.connect(self._abrir_gestion_viajes)
        menu_viajes.addAction(accion_programar_viaje)
        menu_viajes.addAction(accion_ver_viajes)

        # Menú Reportes
        menu_reportes = menubar.addMenu("Reportes")
        accion_dashboard = QAction("Dashboard", self)
        accion_dashboard.triggered.connect(self._abrir_dashboard)
        accion_reporte_ventas = QAction("Reporte de Ventas", self)
        accion_reporte_ventas.triggered.connect(self._abrir_reporte_ventas)
        accion_reporte_vendedores = QAction("Reporte por Vendedor", self)
        accion_reporte_vendedores.triggered.connect(self._abrir_reporte_vendedores)
        menu_reportes.addAction(accion_dashboard)
        menu_reportes.addAction(accion_reporte_ventas)
        menu_reportes.addAction(accion_reporte_vendedores)

    def _crear_menu_vendedor(self, menubar):
        """Crea menús para el rol Vendedor"""

        # Menú Clientes (solo consulta y registro)
        menu_clientes = menubar.addMenu("Clientes")
        accion_consultar_clientes = QAction("Consultar Clientes", self)
        accion_consultar_clientes.triggered.connect(self._abrir_gestion_clientes)
        accion_registrar_cliente = QAction("Registrar Cliente", self)
        accion_registrar_cliente.triggered.connect(self._abrir_gestion_clientes)
        menu_clientes.addAction(accion_consultar_clientes)
        menu_clientes.addAction(accion_registrar_cliente)

        # Menú Ventas
        menu_ventas = menubar.addMenu("Ventas")
        accion_nueva_venta = QAction("Nueva Venta", self)
        accion_nueva_venta.triggered.connect(self._abrir_nueva_venta)
        accion_cancelar_venta = QAction("Cancelar Venta", self)
        accion_cancelar_venta.triggered.connect(self._abrir_cancelacion_venta)
        accion_mis_ventas = QAction("Mis Ventas", self)
        accion_mis_ventas.triggered.connect(self._abrir_mis_ventas)
        menu_ventas.addAction(accion_nueva_venta)
        menu_ventas.addAction(accion_cancelar_venta)
        menu_ventas.addSeparator()
        menu_ventas.addAction(accion_mis_ventas)

        # Menú Consultas
        menu_consultas = menubar.addMenu("Consultas")
        accion_viajes_disponibles = QAction("Viajes Disponibles", self)
        accion_viajes_disponibles.triggered.connect(self._abrir_nueva_venta)
        menu_consultas.addAction(accion_viajes_disponibles)

    def _crear_widget_central(self):
        """Crea el widget central con el dashboard"""
        widget_central = QWidget()
        layout = QVBoxLayout()

        # Encabezado
        self._crear_encabezado(layout)

        # Área de contenido
        self._crear_area_bienvenida(layout)

        widget_central.setLayout(layout)
        self.setCentralWidget(widget_central)

    def _crear_encabezado(self, layout):
        """Crea el encabezado con información del usuario"""
        encabezado = QWidget()
        encabezado.setStyleSheet("background-color: #1976D2; padding: 15px;")
        layout_encabezado = QHBoxLayout()

        # Título
        titulo = QLabel("Sistema de Gestión de Pasajes - Copacabana")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        titulo.setStyleSheet("color: white;")
        layout_encabezado.addWidget(titulo)

        layout_encabezado.addStretch()

        # Información del usuario
        info_usuario = QLabel(f"{self.usuario.nombre} ({self.usuario.rol})")
        info_usuario.setFont(QFont("Arial", 11))
        info_usuario.setStyleSheet("color: white;")
        layout_encabezado.addWidget(info_usuario)

        # Botón cerrar sesión
        btn_cerrar_sesion = QPushButton("Cerrar Sesión")
        btn_cerrar_sesion.setStyleSheet("""
            QPushButton {
                background-color: #D32F2F;
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #B71C1C;
            }
        """)
        btn_cerrar_sesion.clicked.connect(self._cerrar_sesion)
        layout_encabezado.addWidget(btn_cerrar_sesion)

        encabezado.setLayout(layout_encabezado)
        layout.addWidget(encabezado)

    def _crear_area_bienvenida(self, layout):
        """Crea el área de bienvenida"""
        widget_bienvenida = QWidget()
        layout_bienvenida = QVBoxLayout()
        layout_bienvenida.setAlignment(Qt.AlignmentFlag.AlignCenter)

        titulo = QLabel(f"Bienvenido/a, {self.usuario.nombre}")
        titulo.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout_bienvenida.addWidget(titulo)

        subtitulo = QLabel(f"Rol: {self.usuario.rol}")
        subtitulo.setFont(QFont("Arial", 14))
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitulo.setStyleSheet("color: #666; margin-top: 10px;")
        layout_bienvenida.addWidget(subtitulo)

        instruccion = QLabel("Seleccione una opción del menú superior para comenzar")
        instruccion.setFont(QFont("Arial", 12))
        instruccion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        instruccion.setStyleSheet("color: #999; margin-top: 30px;")
        layout_bienvenida.addWidget(instruccion)

        widget_bienvenida.setLayout(layout_bienvenida)
        layout.addWidget(widget_bienvenida)

    def _abrir_gestion_usuarios(self):
        """Abre la ventana de gestión de usuarios"""
        from views.usuario_view import UsuarioView
        self.ventana_usuarios = UsuarioView()
        self.ventana_usuarios.show()

    def _abrir_gestion_clientes(self):
        """Abre la ventana de gestión de clientes"""
        from views.cliente_view import ClienteView
        self.ventana_clientes = ClienteView()
        self.ventana_clientes.show()

    def _abrir_gestion_choferes(self):
        """Abre la ventana de gestión de choferes"""
        from views.chofer_view import ChoferView
        self.ventana_choferes = ChoferView()
        self.ventana_choferes.show()

    def _abrir_gestion_vehiculos(self):
        """Abre la ventana de gestión de vehículos"""
        from views.vehiculo_view import VehiculoView
        self.ventana_vehiculos = VehiculoView()
        self.ventana_vehiculos.show()

    def _abrir_gestion_rutas(self):
        """Abre la ventana de gestión de rutas"""
        from views.ruta_view import RutaView
        self.ventana_rutas = RutaView()
        self.ventana_rutas.show()

    def _abrir_gestion_viajes(self):
        """Abre la ventana de gestión de viajes"""
        from views.viaje_view import ViajeView
        self.ventana_viajes = ViajeView()
        self.ventana_viajes.show()

    def _abrir_nueva_venta(self):
        """Abre la ventana de nueva venta"""
        from views.venta_view import VentaView
        self.ventana_venta = VentaView()
        self.ventana_venta.show()

    def _abrir_cancelacion_venta(self):
        """Abre la ventana de cancelación de ventas"""
        from views.cancelacion_view import CancelacionView
        self.ventana_cancelacion = CancelacionView()
        self.ventana_cancelacion.show()

    def _abrir_mis_ventas(self):
        """Abre la ventana de mis ventas"""
        from views.reporte_ventas_view import ReporteVentasView
        self.ventana_mis_ventas = ReporteVentasView()
        self.ventana_mis_ventas.show()

    def _abrir_dashboard(self):
        """Abre el dashboard con KPIs"""
        from views.dashboard_view import DashboardView
        self.ventana_dashboard = DashboardView()
        self.ventana_dashboard.show()

    def _abrir_reporte_ventas(self):
        """Abre el reporte de ventas"""
        from views.reporte_ventas_view import ReporteVentasView
        self.ventana_reporte_ventas = ReporteVentasView()
        self.ventana_reporte_ventas.show()

    def _abrir_reporte_vendedores(self):
        """Abre el reporte de vendedores"""
        from views.reporte_vendedores_view import ReporteVendedoresView
        self.ventana_reporte_vendedores = ReporteVendedoresView()
        self.ventana_reporte_vendedores.show()

    def _cerrar_sesion(self):
        """Cierra la sesión del usuario actual"""
        respuesta = QMessageBox.question(
            self,
            "Cerrar Sesión",
            "¿Está seguro que desea cerrar sesión?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            UsuarioController.logout()
            self.close()

    def _salir(self):
        """Sale de la aplicación"""
        respuesta = QMessageBox.question(
            self,
            "Salir",
            "¿Está seguro que desea salir de la aplicación?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            self.close()

    def _mostrar_acerca_de(self):
        """Muestra información sobre el sistema"""
        QMessageBox.information(
            self,
            "Acerca de",
            "Sistema de Gestión de Venta de Pasajes\n"
            "Empresa: Copacabana\n"
            "Versión: 1.0.0\n\n"
            "Desarrollado por el Grupo 4"
        )

    def centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        from PyQt6.QtGui import QScreen
        screen = QScreen.availableGeometry(self.screen())
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
