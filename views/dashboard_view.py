"""
Vista de Dashboard
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                              QPushButton, QMessageBox, QGridLayout, QFrame,
                              QTableWidget, QTableWidgetItem, QHeaderView,
                              QAbstractItemView, QGroupBox, QScrollArea)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor
from controllers.reporte_controller import ReporteController


class DashboardView(QWidget):
    """Vista de Dashboard con KPIs principales"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_datos()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        # Scroll area para contenido
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        widget_contenido = QWidget()
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Dashboard - Indicadores Clave")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold; margin: 15px;")
        layout.addWidget(titulo)

        # Botón actualizar
        btn_actualizar = QPushButton("Actualizar Datos")
        btn_actualizar.setFixedWidth(150)
        btn_actualizar.clicked.connect(self.cargar_datos)
        btn_actualizar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
        layout.addWidget(btn_actualizar)

        # Grid de KPIs principales
        self.kpis_widget = QWidget()
        self.kpis_layout = QGridLayout()
        self.kpis_widget.setLayout(self.kpis_layout)
        layout.addWidget(self.kpis_widget)

        # Sección de top rutas
        self.grupo_top_rutas = self.crear_grupo_top_rutas()
        layout.addWidget(self.grupo_top_rutas)

        # Sección de métodos de pago
        self.grupo_metodos_pago = self.crear_grupo_metodos_pago()
        layout.addWidget(self.grupo_metodos_pago)

        layout.addStretch()
        widget_contenido.setLayout(layout)
        scroll.setWidget(widget_contenido)

        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

    def crear_kpi_card(self, titulo, valor, subtitulo="", color="#1976D2"):
        """Crea una tarjeta de KPI"""
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-left: 5px solid {color};
                border-radius: 5px;
                padding: 15px;
            }}
        """)

        layout = QVBoxLayout()

        # Título
        lbl_titulo = QLabel(titulo)
        lbl_titulo.setStyleSheet("font-size: 12px; color: #666; font-weight: bold;")
        layout.addWidget(lbl_titulo)

        # Valor principal
        lbl_valor = QLabel(valor)
        lbl_valor.setStyleSheet(f"font-size: 28px; font-weight: bold; color: {color}; margin: 5px 0;")
        layout.addWidget(lbl_valor)

        # Subtítulo
        if subtitulo:
            lbl_subtitulo = QLabel(subtitulo)
            lbl_subtitulo.setStyleSheet("font-size: 11px; color: #999;")
            layout.addWidget(lbl_subtitulo)

        frame.setLayout(layout)
        return frame

    def crear_grupo_top_rutas(self):
        """Crea el grupo de top rutas"""
        grupo = QGroupBox("Top 5 Rutas del Mes")
        grupo.setStyleSheet("QGroupBox { font-weight: bold; }")
        layout = QVBoxLayout()

        self.tabla_top_rutas = QTableWidget()
        self.tabla_top_rutas.setColumnCount(3)
        self.tabla_top_rutas.setHorizontalHeaderLabels(["Ruta", "Ventas", "Total (Bs)"])
        self.tabla_top_rutas.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_top_rutas.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla_top_rutas.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_top_rutas.setMaximumHeight(200)

        layout.addWidget(self.tabla_top_rutas)
        grupo.setLayout(layout)
        return grupo

    def crear_grupo_metodos_pago(self):
        """Crea el grupo de métodos de pago"""
        grupo = QGroupBox("Ventas por Método de Pago (Mes Actual)")
        grupo.setStyleSheet("QGroupBox { font-weight: bold; }")
        layout = QVBoxLayout()

        self.tabla_metodos_pago = QTableWidget()
        self.tabla_metodos_pago.setColumnCount(3)
        self.tabla_metodos_pago.setHorizontalHeaderLabels(["Método", "Cantidad", "Total (Bs)"])
        self.tabla_metodos_pago.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_metodos_pago.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla_metodos_pago.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_metodos_pago.setMaximumHeight(150)

        layout.addWidget(self.tabla_metodos_pago)
        grupo.setLayout(layout)
        return grupo

    def cargar_datos(self):
        """Carga los datos del dashboard"""
        exito, mensaje, kpis = ReporteController.obtener_kpis_dashboard()

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        # Limpiar KPIs anteriores
        while self.kpis_layout.count():
            item = self.kpis_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        # KPI: Ventas de hoy
        card_hoy = self.crear_kpi_card(
            "VENTAS DE HOY",
            f"{kpis['ventas_hoy']['cantidad']}",
            f"Bs. {kpis['ventas_hoy']['total']:,.2f}",
            "#4CAF50"
        )
        self.kpis_layout.addWidget(card_hoy, 0, 0)

        # KPI: Ventas de la semana
        card_semana = self.crear_kpi_card(
            "VENTAS DE LA SEMANA",
            f"{kpis['ventas_semana']['cantidad']}",
            f"Bs. {kpis['ventas_semana']['total']:,.2f}",
            "#2196F3"
        )
        self.kpis_layout.addWidget(card_semana, 0, 1)

        # KPI: Ventas del mes
        card_mes = self.crear_kpi_card(
            "VENTAS DEL MES",
            f"{kpis['ventas_mes']['cantidad']}",
            f"Bs. {kpis['ventas_mes']['total']:,.2f}",
            "#FF9800"
        )
        self.kpis_layout.addWidget(card_mes, 0, 2)

        # KPI: Total clientes
        card_clientes = self.crear_kpi_card(
            "CLIENTES REGISTRADOS",
            f"{kpis['total_clientes']}",
            "Base de datos",
            "#9C27B0"
        )
        self.kpis_layout.addWidget(card_clientes, 1, 0)

        # KPI: Próximos viajes
        card_viajes = self.crear_kpi_card(
            "PRÓXIMOS VIAJES",
            f"{kpis['proximos_viajes']}",
            "Programados",
            "#00BCD4"
        )
        self.kpis_layout.addWidget(card_viajes, 1, 1)

        # KPI: Asientos vendidos hoy
        card_asientos = self.crear_kpi_card(
            "ASIENTOS VENDIDOS HOY",
            f"{kpis['asientos_vendidos_hoy']}",
            "Pasajeros",
            "#F44336"
        )
        self.kpis_layout.addWidget(card_asientos, 1, 2)

        # Cargar top rutas
        self.cargar_top_rutas(kpis['top_rutas'])

        # Cargar métodos de pago
        self.cargar_metodos_pago(kpis['ventas_por_metodo_pago'])

    def cargar_top_rutas(self, rutas):
        """Carga la tabla de top rutas"""
        self.tabla_top_rutas.setRowCount(len(rutas))

        for fila, ruta in enumerate(rutas):
            # Ruta
            self.tabla_top_rutas.setItem(fila, 0, QTableWidgetItem(ruta['ruta']))

            # Cantidad
            cantidad_item = QTableWidgetItem(str(ruta['cantidad']))
            cantidad_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla_top_rutas.setItem(fila, 1, cantidad_item)

            # Total
            total_item = QTableWidgetItem(f"{ruta['total']:,.2f}")
            total_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla_top_rutas.setItem(fila, 2, total_item)

            # Color de fondo según posición
            if fila == 0:
                color = QColor(255, 235, 59, 80)  # Oro
            elif fila == 1:
                color = QColor(189, 189, 189, 80)  # Plata
            elif fila == 2:
                color = QColor(205, 127, 50, 80)  # Bronce
            else:
                color = QColor(240, 240, 240)

            for col in range(3):
                self.tabla_top_rutas.item(fila, col).setBackground(color)

    def cargar_metodos_pago(self, metodos):
        """Carga la tabla de métodos de pago"""
        self.tabla_metodos_pago.setRowCount(len(metodos))

        for fila, metodo in enumerate(metodos):
            # Método
            self.tabla_metodos_pago.setItem(fila, 0, QTableWidgetItem(metodo['metodo']))

            # Cantidad
            cantidad_item = QTableWidgetItem(str(metodo['cantidad']))
            cantidad_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla_metodos_pago.setItem(fila, 1, cantidad_item)

            # Total
            total_item = QTableWidgetItem(f"{metodo['total']:,.2f}")
            total_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla_metodos_pago.setItem(fila, 2, total_item)
