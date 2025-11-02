"""
Vista de Gestión de Rutas
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QMessageBox, QHeaderView, QDialog, QLabel, QLineEdit,
    QComboBox, QFormLayout, QDoubleSpinBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.ruta_controller import RutaController
from models.ruta import Ruta


class RutaView(QWidget):
    """Vista para gestionar rutas"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_rutas()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Gestión de Rutas")
        self.setMinimumSize(1000, 600)

        layout = QVBoxLayout()

        # Encabezado
        titulo = QLabel("Gestión de Rutas Interdepartamentales")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de rutas
        self._crear_tabla(layout)

        # Información adicional
        self.label_info = QLabel("Total de rutas: 0")
        self.label_info.setStyleSheet("color: #666;")
        layout.addWidget(self.label_info)

        self.setLayout(layout)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_nuevo = QPushButton("Nueva Ruta")
        btn_nuevo.clicked.connect(self._nueva_ruta)
        btn_nuevo.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        layout_botones.addWidget(btn_nuevo)

        btn_editar = QPushButton("Editar")
        btn_editar.clicked.connect(self._editar_ruta)
        btn_editar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
        layout_botones.addWidget(btn_editar)

        btn_eliminar = QPushButton("Eliminar")
        btn_eliminar.clicked.connect(self._eliminar_ruta)
        btn_eliminar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
        layout_botones.addWidget(btn_eliminar)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_rutas)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de rutas"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(7)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Origen", "Destino", "Tipo Bus", "Precio (Bs)", "Duración (hrs)", "Estado"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

    def cargar_rutas(self):
        """Carga todas las rutas"""
        exito, mensaje, rutas = RutaController.obtener_todas_rutas()

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self.tabla.setRowCount(0)
        for r in rutas:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(r.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(r.origen))
            self.tabla.setItem(fila, 2, QTableWidgetItem(r.destino))
            self.tabla.setItem(fila, 3, QTableWidgetItem(r.tipo_bus))
            self.tabla.setItem(fila, 4, QTableWidgetItem(f"{r.precio_base:.2f}"))
            self.tabla.setItem(fila, 5, QTableWidgetItem(f"{r.duracion_estimada_horas:.1f}"))
            self.tabla.setItem(fila, 6, QTableWidgetItem(r.estado))

        self.label_info.setText(f"Total de rutas: {len(rutas)}")

    def _nueva_ruta(self):
        """Abre el diálogo para crear una nueva ruta"""
        dialogo = FormularioRutaDialog(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_rutas()

    def _editar_ruta(self):
        """Edita la ruta seleccionada"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una ruta")
            return

        id_ruta = int(self.tabla.item(fila, 0).text())
        dialogo = FormularioRutaDialog(self, id_ruta)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_rutas()

    def _eliminar_ruta(self):
        """Elimina la ruta seleccionada"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una ruta")
            return

        origen = self.tabla.item(fila, 1).text()
        destino = self.tabla.item(fila, 2).text()
        respuesta = QMessageBox.question(
            self, "Confirmar",
            f"¿Está seguro de eliminar la ruta {origen} → {destino}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            id_ruta = int(self.tabla.item(fila, 0).text())
            exito, mensaje = RutaController.eliminar_ruta(id_ruta)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_rutas()
            else:
                QMessageBox.warning(self, "Error", mensaje)


class FormularioRutaDialog(QDialog):
    """Diálogo para crear/editar rutas"""

    def __init__(self, parent=None, id_ruta=None):
        super().__init__(parent)
        self.id_ruta = id_ruta
        self.inicializar_ui()
        if id_ruta:
            self.cargar_datos()

    def inicializar_ui(self):
        """Configura la interfaz del formulario"""
        self.setWindowTitle("Nueva Ruta" if not self.id_ruta else "Editar Ruta")
        self.setMinimumWidth(500)

        layout = QFormLayout()

        self.input_descripcion = QLineEdit()
        self.input_descripcion.setPlaceholderText("Ej: Oruro - La Paz")

        self.input_origen = QLineEdit()
        self.input_destino = QLineEdit()

        self.combo_tipo_bus = QComboBox()
        self.combo_tipo_bus.addItems(Ruta.TIPOS_BUS)

        self.input_precio = QDoubleSpinBox()
        self.input_precio.setRange(0, 1000)
        self.input_precio.setDecimals(2)
        self.input_precio.setValue(50.00)
        self.input_precio.setPrefix("Bs. ")

        self.input_duracion = QDoubleSpinBox()
        self.input_duracion.setRange(0.5, 24)
        self.input_duracion.setDecimals(1)
        self.input_duracion.setValue(3.0)
        self.input_duracion.setSuffix(" hrs")

        self.combo_estado = QComboBox()
        self.combo_estado.addItems(Ruta.ESTADOS)

        layout.addRow("Descripción:", self.input_descripcion)
        layout.addRow("Origen:", self.input_origen)
        layout.addRow("Destino:", self.input_destino)
        layout.addRow("Tipo de Bus:", self.combo_tipo_bus)
        layout.addRow("Precio Base:", self.input_precio)
        layout.addRow("Duración Estimada:", self.input_duracion)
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
        """Carga los datos de la ruta a editar"""
        ruta = Ruta.obtener_por_id(self.id_ruta)
        if ruta:
            self.input_descripcion.setText(ruta.descripcion)
            self.input_origen.setText(ruta.origen)
            self.input_destino.setText(ruta.destino)
            self.combo_tipo_bus.setCurrentText(ruta.tipo_bus)
            self.input_precio.setValue(float(ruta.precio_base))
            self.input_duracion.setValue(float(ruta.duracion_estimada_horas))
            self.combo_estado.setCurrentText(ruta.estado)

    def _guardar(self):
        """Guarda la ruta"""
        if not self.id_ruta:
            exito, mensaje, id_r = RutaController.crear_ruta(
                self.input_descripcion.text().strip(),
                self.input_origen.text().strip(),
                self.input_destino.text().strip(),
                self.combo_tipo_bus.currentText(),
                self.input_precio.value(),
                self.input_duracion.value()
            )
        else:
            exito, mensaje = RutaController.actualizar_ruta(
                self.id_ruta,
                self.input_descripcion.text().strip(),
                self.input_origen.text().strip(),
                self.input_destino.text().strip(),
                self.combo_tipo_bus.currentText(),
                self.input_precio.value(),
                self.input_duracion.value(),
                self.combo_estado.currentText()
            )

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
