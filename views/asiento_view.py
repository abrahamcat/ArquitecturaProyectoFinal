"""
Vista de Configuración de Asientos
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QMessageBox, QHeaderView, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.asiento_controller import AsientoController


class AsientoView(QWidget):
    """Vista para configurar asientos de un vehículo"""

    def __init__(self, id_vehiculo, placa):
        super().__init__()
        self.id_vehiculo = id_vehiculo
        self.placa = placa
        self.inicializar_ui()
        self.cargar_asientos()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle(f"Configuración de Asientos - {self.placa}")
        self.setMinimumSize(800, 600)

        layout = QVBoxLayout()

        # Encabezado
        titulo = QLabel(f"Asientos del Vehículo: {self.placa}")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de asientos
        self._crear_tabla(layout)

        # Información
        self.label_info = QLabel("Total de asientos: 0")
        self.label_info.setStyleSheet("color: #666;")
        layout.addWidget(self.label_info)

        self.setLayout(layout)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_generar = QPushButton("Generar Asientos Automáticamente")
        btn_generar.clicked.connect(self._generar_automatico)
        btn_generar.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px;")
        layout_botones.addWidget(btn_generar)

        btn_eliminar_todos = QPushButton("Eliminar Todos")
        btn_eliminar_todos.clicked.connect(self._eliminar_todos)
        btn_eliminar_todos.setStyleSheet("background-color: #f44336; color: white; padding: 10px;")
        layout_botones.addWidget(btn_eliminar_todos)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_asientos)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de asientos"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(6)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nro. Asiento", "Tipo", "Piso", "Fila", "Columna"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

    def cargar_asientos(self):
        """Carga todos los asientos del vehículo"""
        exito, mensaje, asientos = AsientoController.obtener_asientos_vehiculo(self.id_vehiculo)

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self.tabla.setRowCount(0)
        for a in asientos:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(a.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(str(a.nro_asiento)))
            self.tabla.setItem(fila, 2, QTableWidgetItem(a.tipo))
            self.tabla.setItem(fila, 3, QTableWidgetItem(str(a.piso)))
            self.tabla.setItem(fila, 4, QTableWidgetItem(str(a.fila)))
            self.tabla.setItem(fila, 5, QTableWidgetItem(str(a.columna)))

        self.label_info.setText(f"Total de asientos: {len(asientos)}")

    def _generar_automatico(self):
        """Genera asientos automáticamente"""
        respuesta = QMessageBox.question(
            self, "Confirmar",
            "Se eliminarán todos los asientos existentes y se generarán nuevos.\n"
            "¿Desea continuar?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            exito, mensaje = AsientoController.generar_asientos_automatico(self.id_vehiculo)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_asientos()
            else:
                QMessageBox.warning(self, "Error", mensaje)

    def _eliminar_todos(self):
        """Elimina todos los asientos del vehículo"""
        respuesta = QMessageBox.question(
            self, "Confirmar",
            "¿Está seguro de eliminar todos los asientos?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            exito, mensaje = AsientoController.eliminar_asientos_vehiculo(self.id_vehiculo)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_asientos()
            else:
                QMessageBox.warning(self, "Error", mensaje)
