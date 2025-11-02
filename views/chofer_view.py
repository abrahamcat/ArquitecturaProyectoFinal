"""
Vista de Gestión de Choferes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QMessageBox, QHeaderView, QDialog, QLabel, QLineEdit,
    QFormLayout, QGroupBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.chofer_controller import ChoferController


class ChoferView(QWidget):
    """Vista para gestionar choferes (solo Administrador)"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_choferes()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Gestión de Choferes")
        self.setMinimumSize(900, 600)

        layout = QVBoxLayout()

        # Encabezado
        self._crear_encabezado(layout)

        # Barra de búsqueda
        self._crear_barra_busqueda(layout)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de choferes
        self._crear_tabla(layout)

        # Información adicional
        self._crear_info_adicional(layout)

        self.setLayout(layout)

    def _crear_encabezado(self, layout):
        """Crea el encabezado"""
        titulo = QLabel("Gestión de Choferes")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

    def _crear_barra_busqueda(self, layout):
        """Crea la barra de búsqueda"""
        grupo_busqueda = QGroupBox("Búsqueda de Choferes")
        layout_busqueda = QHBoxLayout()

        label_buscar = QLabel("Buscar:")
        layout_busqueda.addWidget(label_buscar)

        self.input_busqueda = QLineEdit()
        self.input_busqueda.setPlaceholderText("Nombre, CI o licencia...")
        self.input_busqueda.textChanged.connect(self._buscar_choferes)
        layout_busqueda.addWidget(self.input_busqueda)

        btn_limpiar = QPushButton("Limpiar")
        btn_limpiar.clicked.connect(self._limpiar_busqueda)
        layout_busqueda.addWidget(btn_limpiar)

        grupo_busqueda.setLayout(layout_busqueda)
        layout.addWidget(grupo_busqueda)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_nuevo = QPushButton("Nuevo Chofer")
        btn_nuevo.clicked.connect(self._nuevo_chofer)
        btn_nuevo.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        layout_botones.addWidget(btn_nuevo)

        btn_editar = QPushButton("Editar Chofer")
        btn_editar.clicked.connect(self._editar_chofer)
        btn_editar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
        layout_botones.addWidget(btn_editar)

        btn_eliminar = QPushButton("Eliminar Chofer")
        btn_eliminar.clicked.connect(self._eliminar_chofer)
        btn_eliminar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
        layout_botones.addWidget(btn_eliminar)

        btn_historial = QPushButton("Ver Historial")
        btn_historial.clicked.connect(self._ver_historial)
        btn_historial.setStyleSheet("background-color: #9C27B0; color: white; padding: 8px;")
        layout_botones.addWidget(btn_historial)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_choferes)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de choferes"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombre", "CI", "Teléfono", "Licencia"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

    def _crear_info_adicional(self, layout):
        """Crea el área de información adicional"""
        self.label_info = QLabel("Total de choferes: 0")
        self.label_info.setFont(QFont("Arial", 9))
        self.label_info.setStyleSheet("color: #666;")
        layout.addWidget(self.label_info)

    def cargar_choferes(self):
        """Carga todos los choferes en la tabla"""
        exito, mensaje, choferes = ChoferController.obtener_todos_choferes()

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self._mostrar_choferes_en_tabla(choferes)

    def _buscar_choferes(self):
        """Busca choferes según el criterio ingresado"""
        criterio = self.input_busqueda.text().strip()

        if not criterio:
            self.cargar_choferes()
            return

        if len(criterio) < 2:
            return

        exito, mensaje, choferes = ChoferController.buscar_choferes(criterio)

        if exito:
            self._mostrar_choferes_en_tabla(choferes)

    def _mostrar_choferes_en_tabla(self, choferes):
        """Muestra una lista de choferes en la tabla"""
        self.tabla.setRowCount(0)
        for chofer in choferes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(chofer.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(chofer.nombre))
            self.tabla.setItem(fila, 2, QTableWidgetItem(chofer.ci))
            self.tabla.setItem(fila, 3, QTableWidgetItem(chofer.telefono or ""))
            self.tabla.setItem(fila, 4, QTableWidgetItem(chofer.licencia_conducir))

        self.label_info.setText(f"Total de choferes: {len(choferes)}")

    def _limpiar_busqueda(self):
        """Limpia la búsqueda y recarga todos los choferes"""
        self.input_busqueda.clear()
        self.cargar_choferes()

    def _nuevo_chofer(self):
        """Abre el diálogo para crear un nuevo chofer"""
        dialogo = FormularioChoferDialog(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_choferes()

    def _editar_chofer(self):
        """Edita el chofer seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un chofer")
            return

        id_chofer = int(self.tabla.item(fila, 0).text())
        dialogo = FormularioChoferDialog(self, id_chofer)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_choferes()

    def _eliminar_chofer(self):
        """Elimina el chofer seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un chofer")
            return

        nombre = self.tabla.item(fila, 1).text()
        respuesta = QMessageBox.question(
            self, "Confirmar",
            f"¿Está seguro de eliminar al chofer {nombre}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            id_chofer = int(self.tabla.item(fila, 0).text())
            exito, mensaje = ChoferController.eliminar_chofer(id_chofer)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_choferes()
            else:
                QMessageBox.warning(self, "Error", mensaje)

    def _ver_historial(self):
        """Muestra el historial de viajes del chofer seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un chofer")
            return

        id_chofer = int(self.tabla.item(fila, 0).text())
        nombre = self.tabla.item(fila, 1).text()

        exito, mensaje, viajes = ChoferController.obtener_historial_viajes(id_chofer)

        if exito:
            if viajes:
                texto_viajes = f"Historial de {nombre}\n\n"
                texto_viajes += f"Total de viajes: {len(viajes)}\n\n"
                for i, viaje in enumerate(viajes[:10], 1):
                    texto_viajes += (
                        f"{i}. {viaje['origen']} → {viaje['destino']}\n"
                        f"   Fecha: {viaje['fecha']} {viaje['hora']}\n"
                        f"   Estado: {viaje['estado']} | Rol: {viaje['rol']}\n\n"
                    )
                if len(viajes) > 10:
                    texto_viajes += f"... y {len(viajes) - 10} viajes más"
                QMessageBox.information(self, "Historial de Viajes", texto_viajes)
            else:
                QMessageBox.information(self, "Historial", f"{nombre} no tiene viajes registrados")


class FormularioChoferDialog(QDialog):
    """Diálogo para crear/editar choferes"""

    def __init__(self, parent=None, id_chofer=None):
        super().__init__(parent)
        self.id_chofer = id_chofer
        self.inicializar_ui()
        if id_chofer:
            self.cargar_datos()

    def inicializar_ui(self):
        """Configura la interfaz del formulario"""
        self.setWindowTitle("Nuevo Chofer" if not self.id_chofer else "Editar Chofer")
        self.setMinimumWidth(450)

        layout = QFormLayout()

        self.input_nombre = QLineEdit()
        self.input_ci = QLineEdit()
        self.input_ci.setPlaceholderText("Ej: 1234567-4OR")
        self.input_telefono = QLineEdit()
        self.input_telefono.setPlaceholderText("Ej: 71234567")
        self.input_licencia = QLineEdit()
        self.input_licencia.setPlaceholderText("Ej: LIC-123456")

        layout.addRow("Nombre Completo:", self.input_nombre)
        layout.addRow("CI:", self.input_ci)
        layout.addRow("Teléfono:", self.input_telefono)
        layout.addRow("Licencia de Conducir:", self.input_licencia)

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
        """Carga los datos del chofer a editar"""
        from models.chofer import Chofer
        chofer = Chofer.obtener_por_id(self.id_chofer)
        if chofer:
            self.input_nombre.setText(chofer.nombre)
            self.input_ci.setText(chofer.ci)
            if chofer.telefono:
                self.input_telefono.setText(chofer.telefono)
            self.input_licencia.setText(chofer.licencia_conducir)

    def _guardar(self):
        """Guarda el chofer"""
        if not self.id_chofer:
            # Crear nuevo
            exito, mensaje, id_chofer = ChoferController.crear_chofer(
                self.input_nombre.text().strip(),
                self.input_ci.text().strip(),
                self.input_telefono.text().strip() or None,
                self.input_licencia.text().strip()
            )
        else:
            # Actualizar
            exito, mensaje = ChoferController.actualizar_chofer(
                self.id_chofer,
                self.input_nombre.text().strip(),
                self.input_ci.text().strip(),
                self.input_telefono.text().strip() or None,
                self.input_licencia.text().strip()
            )

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
