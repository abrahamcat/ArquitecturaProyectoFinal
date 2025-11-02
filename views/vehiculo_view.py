"""
Vista de Gestión de Vehículos
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QMessageBox, QHeaderView, QDialog, QLabel, QLineEdit,
    QComboBox, QFormLayout, QGroupBox, QSpinBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.vehiculo_controller import VehiculoController
from models.vehiculo import Vehiculo


class VehiculoView(QWidget):
    """Vista para gestionar vehículos"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_vehiculos()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Gestión de Vehículos")
        self.setMinimumSize(1000, 600)

        layout = QVBoxLayout()

        # Encabezado
        titulo = QLabel("Gestión de Vehículos")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de vehículos
        self._crear_tabla(layout)

        # Información adicional
        self.label_info = QLabel("Total de vehículos: 0")
        self.label_info.setStyleSheet("color: #666;")
        layout.addWidget(self.label_info)

        self.setLayout(layout)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_nuevo = QPushButton("Nuevo Vehículo")
        btn_nuevo.clicked.connect(self._nuevo_vehiculo)
        btn_nuevo.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        layout_botones.addWidget(btn_nuevo)

        btn_editar = QPushButton("Editar")
        btn_editar.clicked.connect(self._editar_vehiculo)
        btn_editar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
        layout_botones.addWidget(btn_editar)

        btn_eliminar = QPushButton("Eliminar")
        btn_eliminar.clicked.connect(self._eliminar_vehiculo)
        btn_eliminar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
        layout_botones.addWidget(btn_eliminar)

        btn_asientos = QPushButton("Configurar Asientos")
        btn_asientos.clicked.connect(self._configurar_asientos)
        btn_asientos.setStyleSheet("background-color: #FF9800; color: white; padding: 8px;")
        layout_botones.addWidget(btn_asientos)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_vehiculos)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de vehículos"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(8)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Placa", "Marca", "Modelo", "Año", "Tipo", "Capacidad", "Estado"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

    def cargar_vehiculos(self):
        """Carga todos los vehículos"""
        exito, mensaje, vehiculos = VehiculoController.obtener_todos_vehiculos()

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self.tabla.setRowCount(0)
        for v in vehiculos:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(v.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(v.placa))
            self.tabla.setItem(fila, 2, QTableWidgetItem(v.marca))
            self.tabla.setItem(fila, 3, QTableWidgetItem(v.modelo))
            self.tabla.setItem(fila, 4, QTableWidgetItem(str(v.año)))
            self.tabla.setItem(fila, 5, QTableWidgetItem(v.tipo))
            self.tabla.setItem(fila, 6, QTableWidgetItem(str(v.capacidad)))
            self.tabla.setItem(fila, 7, QTableWidgetItem(v.estado))

        self.label_info.setText(f"Total de vehículos: {len(vehiculos)}")

    def _nuevo_vehiculo(self):
        """Abre el diálogo para crear un nuevo vehículo"""
        dialogo = FormularioVehiculoDialog(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_vehiculos()

    def _editar_vehiculo(self):
        """Edita el vehículo seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un vehículo")
            return

        id_vehiculo = int(self.tabla.item(fila, 0).text())
        dialogo = FormularioVehiculoDialog(self, id_vehiculo)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_vehiculos()

    def _eliminar_vehiculo(self):
        """Elimina el vehículo seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un vehículo")
            return

        placa = self.tabla.item(fila, 1).text()
        respuesta = QMessageBox.question(
            self, "Confirmar",
            f"¿Está seguro de eliminar el vehículo {placa}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            id_vehiculo = int(self.tabla.item(fila, 0).text())
            exito, mensaje = VehiculoController.eliminar_vehiculo(id_vehiculo)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_vehiculos()
            else:
                QMessageBox.warning(self, "Error", mensaje)

    def _configurar_asientos(self):
        """Configura los asientos del vehículo seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un vehículo")
            return

        id_vehiculo = int(self.tabla.item(fila, 0).text())
        placa = self.tabla.item(fila, 1).text()

        from views.asiento_view import AsientoView
        self.ventana_asientos = AsientoView(id_vehiculo, placa)
        self.ventana_asientos.show()


class FormularioVehiculoDialog(QDialog):
    """Diálogo para crear/editar vehículos"""

    def __init__(self, parent=None, id_vehiculo=None):
        super().__init__(parent)
        self.id_vehiculo = id_vehiculo
        self.inicializar_ui()
        if id_vehiculo:
            self.cargar_datos()

    def inicializar_ui(self):
        """Configura la interfaz del formulario"""
        self.setWindowTitle("Nuevo Vehículo" if not self.id_vehiculo else "Editar Vehículo")
        self.setMinimumWidth(500)

        layout = QFormLayout()

        self.input_placa = QLineEdit()
        self.input_placa.setPlaceholderText("Ej: 1234-ABC")

        self.input_marca = QLineEdit()
        self.input_modelo = QLineEdit()

        self.input_año = QSpinBox()
        self.input_año.setRange(2000, 2030)
        self.input_año.setValue(2023)

        self.combo_tipo = QComboBox()
        self.combo_tipo.addItems(Vehiculo.TIPOS)

        self.input_capacidad = QSpinBox()
        self.input_capacidad.setRange(10, 100)
        self.input_capacidad.setValue(40)

        self.combo_estado = QComboBox()
        self.combo_estado.addItems(Vehiculo.ESTADOS)

        layout.addRow("Placa:", self.input_placa)
        layout.addRow("Marca:", self.input_marca)
        layout.addRow("Modelo:", self.input_modelo)
        layout.addRow("Año:", self.input_año)
        layout.addRow("Tipo:", self.combo_tipo)
        layout.addRow("Capacidad:", self.input_capacidad)
        layout.addRow("Estado:", self.combo_estado)

        # Botones
        layout_botones = QHBoxLayout()
        btn_guardar = QPushButton("Guardar")
        btn_guardar.clicked.connect(self._guardar)
        btn_guardar.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.clicked.connect(self.reject)
        layout_botones.addWidget(btn_guardar)
        layout_botones.addWidget(btn_cancelar)
        layout.addRow(layout_botones)

        self.setLayout(layout)

    def cargar_datos(self):
        """Carga los datos del vehículo a editar"""
        vehiculo = Vehiculo.obtener_por_id(self.id_vehiculo)
        if vehiculo:
            self.input_placa.setText(vehiculo.placa)
            self.input_marca.setText(vehiculo.marca)
            self.input_modelo.setText(vehiculo.modelo)
            self.input_año.setValue(vehiculo.año)
            self.combo_tipo.setCurrentText(vehiculo.tipo)
            self.input_capacidad.setValue(vehiculo.capacidad)
            self.combo_estado.setCurrentText(vehiculo.estado)

    def _guardar(self):
        """Guarda el vehículo"""
        if not self.id_vehiculo:
            exito, mensaje, id_v = VehiculoController.crear_vehiculo(
                self.input_placa.text().strip(),
                self.input_capacidad.value(),
                self.combo_tipo.currentText(),
                self.combo_estado.currentText(),
                self.input_marca.text().strip(),
                self.input_modelo.text().strip(),
                self.input_año.value()
            )
        else:
            exito, mensaje = VehiculoController.actualizar_vehiculo(
                self.id_vehiculo,
                self.input_placa.text().strip(),
                self.input_capacidad.value(),
                self.combo_tipo.currentText(),
                self.combo_estado.currentText(),
                self.input_marca.text().strip(),
                self.input_modelo.text().strip(),
                self.input_año.value()
            )

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
