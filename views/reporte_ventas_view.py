"""
Vista de Reporte de Ventas
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                              QPushButton, QMessageBox, QTableWidget,
                              QTableWidgetItem, QHeaderView, QAbstractItemView,
                              QDateEdit, QGroupBox, QFormLayout)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor
from controllers.reporte_controller import ReporteController
from utils.excel_exporter import ExcelExporter
from datetime import date, timedelta
import os


class ReporteVentasView(QWidget):
    """Vista de Reporte de Ventas con filtros"""

    def __init__(self):
        super().__init__()
        self.ventas_data = []
        self.inicializar_ui()
        self.cargar_datos_mes_actual()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Reporte de Ventas")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(titulo)

        # Grupo de filtros
        grupo_filtros = QGroupBox("Filtros de Búsqueda")
        filtros_layout = QFormLayout()

        # Fecha inicio
        self.fecha_inicio = QDateEdit()
        self.fecha_inicio.setCalendarPopup(True)
        self.fecha_inicio.setDisplayFormat("dd/MM/yyyy")
        primer_dia_mes = date.today().replace(day=1)
        self.fecha_inicio.setDate(QDate(primer_dia_mes.year, primer_dia_mes.month, primer_dia_mes.day))
        filtros_layout.addRow("Fecha Inicio:", self.fecha_inicio)

        # Fecha fin
        self.fecha_fin = QDateEdit()
        self.fecha_fin.setCalendarPopup(True)
        self.fecha_fin.setDisplayFormat("dd/MM/yyyy")
        self.fecha_fin.setDate(QDate.currentDate())
        filtros_layout.addRow("Fecha Fin:", self.fecha_fin)

        grupo_filtros.setLayout(filtros_layout)
        layout.addWidget(grupo_filtros)

        # Botones de acción
        botones_layout = QHBoxLayout()

        btn_hoy = QPushButton("Hoy")
        btn_hoy.clicked.connect(self.filtrar_hoy)

        btn_semana = QPushButton("Esta Semana")
        btn_semana.clicked.connect(self.filtrar_semana)

        btn_mes = QPushButton("Este Mes")
        btn_mes.clicked.connect(self.filtrar_mes)

        btn_buscar = QPushButton("Buscar")
        btn_buscar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px 20px;")
        btn_buscar.clicked.connect(self.buscar_ventas)

        btn_exportar = QPushButton("Exportar a Excel")
        btn_exportar.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px 20px;")
        btn_exportar.clicked.connect(self.exportar_excel)

        botones_layout.addWidget(btn_hoy)
        botones_layout.addWidget(btn_semana)
        botones_layout.addWidget(btn_mes)
        botones_layout.addStretch()
        botones_layout.addWidget(btn_buscar)
        botones_layout.addWidget(btn_exportar)

        layout.addLayout(botones_layout)

        # Resumen
        self.label_resumen = QLabel()
        self.label_resumen.setStyleSheet("font-size: 12px; font-weight: bold; margin: 10px; padding: 10px; background-color: #E3F2FD; border-radius: 5px;")
        layout.addWidget(self.label_resumen)

        # Tabla de ventas
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(13)
        self.tabla.setHorizontalHeaderLabels([
            "N° Boleto", "Fecha", "Hora", "Cliente", "Documento",
            "Origen", "Destino", "Fecha Viaje", "Asiento",
            "Precio (Bs)", "Pago", "Vendedor", "Estado"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

        self.setLayout(layout)

    def filtrar_hoy(self):
        """Filtra ventas del día de hoy"""
        hoy = QDate.currentDate()
        self.fecha_inicio.setDate(hoy)
        self.fecha_fin.setDate(hoy)
        self.buscar_ventas()

    def filtrar_semana(self):
        """Filtra ventas de la semana actual"""
        hoy = date.today()
        inicio_semana = hoy - timedelta(days=hoy.weekday())
        self.fecha_inicio.setDate(QDate(inicio_semana.year, inicio_semana.month, inicio_semana.day))
        self.fecha_fin.setDate(QDate.currentDate())
        self.buscar_ventas()

    def filtrar_mes(self):
        """Filtra ventas del mes actual"""
        hoy = date.today()
        primer_dia = hoy.replace(day=1)
        self.fecha_inicio.setDate(QDate(primer_dia.year, primer_dia.month, primer_dia.day))
        self.fecha_fin.setDate(QDate.currentDate())
        self.buscar_ventas()

    def cargar_datos_mes_actual(self):
        """Carga datos del mes actual al iniciar"""
        self.filtrar_mes()

    def buscar_ventas(self):
        """Busca ventas según los filtros"""
        fecha_inicio = self.fecha_inicio.date().toPyDate()
        fecha_fin = self.fecha_fin.date().toPyDate()

        if fecha_inicio > fecha_fin:
            QMessageBox.warning(self, "Error", "La fecha de inicio no puede ser posterior a la fecha de fin")
            return

        exito, mensaje, ventas = ReporteController.obtener_reporte_ventas(fecha_inicio, fecha_fin)

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        self.ventas_data = ventas
        self.mostrar_ventas(ventas)

    def mostrar_ventas(self, ventas):
        """Muestra las ventas en la tabla"""
        self.tabla.setRowCount(len(ventas))

        total_ventas = 0
        total_vendidos = 0
        total_cancelados = 0

        for fila, venta in enumerate(ventas):
            # N° Boleto
            self.tabla.setItem(fila, 0, QTableWidgetItem(venta['numero_boleto']))

            # Fecha
            fecha_str = venta['fecha_venta'].strftime('%d/%m/%Y') \
                if hasattr(venta['fecha_venta'], 'strftime') else str(venta['fecha_venta'])
            self.tabla.setItem(fila, 1, QTableWidgetItem(fecha_str))

            # Hora
            hora_str = venta['hora_venta'].strftime('%H:%M:%S') \
                if hasattr(venta['hora_venta'], 'strftime') else str(venta['hora_venta'])
            self.tabla.setItem(fila, 2, QTableWidgetItem(hora_str))

            # Cliente
            self.tabla.setItem(fila, 3, QTableWidgetItem(venta['cliente']))

            # Documento
            self.tabla.setItem(fila, 4, QTableWidgetItem(venta['documento']))

            # Origen
            self.tabla.setItem(fila, 5, QTableWidgetItem(venta['origen']))

            # Destino
            self.tabla.setItem(fila, 6, QTableWidgetItem(venta['destino']))

            # Fecha viaje
            fecha_viaje_str = venta['fecha_viaje'].strftime('%d/%m/%Y') \
                if hasattr(venta['fecha_viaje'], 'strftime') else str(venta['fecha_viaje'])
            self.tabla.setItem(fila, 7, QTableWidgetItem(fecha_viaje_str))

            # Asiento
            asiento_item = QTableWidgetItem(str(venta['asiento']))
            asiento_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla.setItem(fila, 8, asiento_item)

            # Precio
            precio_item = QTableWidgetItem(f"{venta['precio']:,.2f}")
            precio_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla.setItem(fila, 9, precio_item)

            # Método de pago
            self.tabla.setItem(fila, 10, QTableWidgetItem(venta['metodo_pago']))

            # Vendedor
            self.tabla.setItem(fila, 11, QTableWidgetItem(venta['vendedor']))

            # Estado
            estado_item = QTableWidgetItem(venta['estado'])
            if venta['estado'] == 'Vendido':
                estado_item.setBackground(QColor(200, 230, 201))
                total_vendidos += 1
                total_ventas += venta['precio']
            elif venta['estado'] == 'Cancelado':
                estado_item.setBackground(QColor(255, 205, 210))
                total_cancelados += 1
            self.tabla.setItem(fila, 12, estado_item)

        # Actualizar resumen
        self.actualizar_resumen(len(ventas), total_vendidos, total_cancelados, total_ventas)

    def actualizar_resumen(self, total, vendidos, cancelados, monto_total):
        """Actualiza el label de resumen"""
        resumen = f"Total de registros: {total} | Vendidos: {vendidos} | Cancelados: {cancelados} | Monto total: Bs. {monto_total:,.2f}"
        self.label_resumen.setText(resumen)

    def exportar_excel(self):
        """Exporta el reporte a Excel"""
        if not self.ventas_data:
            QMessageBox.warning(self, "Sin Datos", "No hay datos para exportar")
            return

        try:
            ruta_archivo = ExcelExporter.exportar_reporte_ventas(self.ventas_data)

            QMessageBox.information(
                self,
                "Exportación Exitosa",
                f"Reporte exportado exitosamente:\n{ruta_archivo}"
            )

            # Abrir archivo automáticamente
            if os.path.exists(ruta_archivo):
                os.startfile(ruta_archivo)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Error al exportar:\n{str(e)}")
