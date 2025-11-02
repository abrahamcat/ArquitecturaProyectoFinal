"""
Vista de Reporte de Vendedores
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


class ReporteVendedoresView(QWidget):
    """Vista de Reporte de Rendimiento por Vendedor"""

    def __init__(self):
        super().__init__()
        self.vendedores_data = []
        self.inicializar_ui()
        self.cargar_datos_mes_actual()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Reporte de Rendimiento por Vendedor")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(titulo)

        # Descripción
        descripcion = QLabel("Análisis de rendimiento de ventas por vendedor")
        descripcion.setStyleSheet("color: #666; margin-bottom: 10px;")
        layout.addWidget(descripcion)

        # Grupo de filtros
        grupo_filtros = QGroupBox("Periodo de Análisis")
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

        btn_semana = QPushButton("Esta Semana")
        btn_semana.clicked.connect(self.filtrar_semana)

        btn_mes = QPushButton("Este Mes")
        btn_mes.clicked.connect(self.filtrar_mes)

        btn_trimestre = QPushButton("Último Trimestre")
        btn_trimestre.clicked.connect(self.filtrar_trimestre)

        btn_buscar = QPushButton("Generar Reporte")
        btn_buscar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px 20px;")
        btn_buscar.clicked.connect(self.buscar_vendedores)

        btn_exportar = QPushButton("Exportar a Excel")
        btn_exportar.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px 20px;")
        btn_exportar.clicked.connect(self.exportar_excel)

        botones_layout.addWidget(btn_semana)
        botones_layout.addWidget(btn_mes)
        botones_layout.addWidget(btn_trimestre)
        botones_layout.addStretch()
        botones_layout.addWidget(btn_buscar)
        botones_layout.addWidget(btn_exportar)

        layout.addLayout(botones_layout)

        # Resumen general
        self.label_resumen = QLabel()
        self.label_resumen.setStyleSheet(
            "font-size: 12px; font-weight: bold; margin: 10px; padding: 10px; "
            "background-color: #E8F5E9; border-radius: 5px;"
        )
        layout.addWidget(self.label_resumen)

        # Tabla de vendedores
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(7)
        self.tabla.setHorizontalHeaderLabels([
            "Vendedor", "Correo", "Total Ventas", "Vendidos",
            "Cancelados", "Total Ingresos (Bs)", "Ticket Promedio (Bs)"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

        self.setLayout(layout)

    def filtrar_semana(self):
        """Filtra por la semana actual"""
        hoy = date.today()
        inicio_semana = hoy - timedelta(days=hoy.weekday())
        self.fecha_inicio.setDate(QDate(inicio_semana.year, inicio_semana.month, inicio_semana.day))
        self.fecha_fin.setDate(QDate.currentDate())
        self.buscar_vendedores()

    def filtrar_mes(self):
        """Filtra por el mes actual"""
        hoy = date.today()
        primer_dia = hoy.replace(day=1)
        self.fecha_inicio.setDate(QDate(primer_dia.year, primer_dia.month, primer_dia.day))
        self.fecha_fin.setDate(QDate.currentDate())
        self.buscar_vendedores()

    def filtrar_trimestre(self):
        """Filtra por el último trimestre"""
        hoy = date.today()
        hace_tres_meses = hoy - timedelta(days=90)
        self.fecha_inicio.setDate(QDate(hace_tres_meses.year, hace_tres_meses.month, hace_tres_meses.day))
        self.fecha_fin.setDate(QDate.currentDate())
        self.buscar_vendedores()

    def cargar_datos_mes_actual(self):
        """Carga datos del mes actual al iniciar"""
        self.filtrar_mes()

    def buscar_vendedores(self):
        """Busca estadísticas de vendedores según los filtros"""
        fecha_inicio = self.fecha_inicio.date().toPyDate()
        fecha_fin = self.fecha_fin.date().toPyDate()

        if fecha_inicio > fecha_fin:
            QMessageBox.warning(self, "Error", "La fecha de inicio no puede ser posterior a la fecha de fin")
            return

        exito, mensaje, vendedores = ReporteController.obtener_reporte_vendedores(fecha_inicio, fecha_fin)

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        self.vendedores_data = vendedores
        self.mostrar_vendedores(vendedores)

    def mostrar_vendedores(self, vendedores):
        """Muestra los vendedores en la tabla"""
        self.tabla.setRowCount(len(vendedores))

        total_ventas = 0
        total_vendidos = 0
        total_cancelados = 0
        total_ingresos = 0

        for fila, vendedor in enumerate(vendedores):
            # Nombre
            nombre_item = QTableWidgetItem(vendedor['nombre'])
            nombre_item.setFont(nombre_item.font())
            self.tabla.setItem(fila, 0, nombre_item)

            # Correo
            self.tabla.setItem(fila, 1, QTableWidgetItem(vendedor['correo']))

            # Total ventas
            total_item = QTableWidgetItem(str(vendedor['total_ventas']))
            total_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla.setItem(fila, 2, total_item)

            # Vendidos
            vendidos_item = QTableWidgetItem(str(vendedor['vendidos']))
            vendidos_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            vendidos_item.setBackground(QColor(200, 230, 201))
            self.tabla.setItem(fila, 3, vendidos_item)

            # Cancelados
            cancelados_item = QTableWidgetItem(str(vendedor['cancelados']))
            cancelados_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if vendedor['cancelados'] > 0:
                cancelados_item.setBackground(QColor(255, 205, 210))
            self.tabla.setItem(fila, 4, cancelados_item)

            # Total ingresos
            ingresos_item = QTableWidgetItem(f"{vendedor['total_ingresos']:,.2f}")
            ingresos_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            # Destacar al mejor vendedor
            if fila == 0 and vendedor['total_ingresos'] > 0:
                ingresos_item.setBackground(QColor(255, 235, 59, 100))  # Dorado
                ingresos_item.setFont(ingresos_item.font())
            self.tabla.setItem(fila, 5, ingresos_item)

            # Ticket promedio
            promedio_item = QTableWidgetItem(f"{vendedor['ticket_promedio']:,.2f}")
            promedio_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla.setItem(fila, 6, promedio_item)

            # Acumular totales
            total_ventas += vendedor['total_ventas']
            total_vendidos += vendedor['vendidos']
            total_cancelados += vendedor['cancelados']
            total_ingresos += vendedor['total_ingresos']

        # Actualizar resumen
        self.actualizar_resumen(len(vendedores), total_ventas, total_vendidos, total_cancelados, total_ingresos)

    def actualizar_resumen(self, cant_vendedores, total_ventas, vendidos, cancelados, ingresos):
        """Actualiza el label de resumen"""
        promedio_por_vendedor = ingresos / cant_vendedores if cant_vendedores > 0 else 0
        resumen = (
            f"Vendedores activos: {cant_vendedores} | "
            f"Total ventas: {total_ventas} | "
            f"Vendidos: {vendidos} | "
            f"Cancelados: {cancelados} | "
            f"Ingresos totales: Bs. {ingresos:,.2f} | "
            f"Promedio por vendedor: Bs. {promedio_por_vendedor:,.2f}"
        )
        self.label_resumen.setText(resumen)

    def exportar_excel(self):
        """Exporta el reporte a Excel"""
        if not self.vendedores_data:
            QMessageBox.warning(self, "Sin Datos", "No hay datos para exportar")
            return

        try:
            ruta_archivo = ExcelExporter.exportar_reporte_vendedores(self.vendedores_data)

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
