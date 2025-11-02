"""
Vista de Gestión de Usuarios
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QPushButton, QMessageBox, QHeaderView,
    QDialog, QLabel, QLineEdit, QComboBox, QFormLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.usuario_controller import UsuarioController


class UsuarioView(QWidget):
    """Vista para gestionar usuarios (solo Administrador)"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_usuarios()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Gestión de Usuarios")
        self.setMinimumSize(800, 600)

        layout = QVBoxLayout()

        # Encabezado
        self._crear_encabezado(layout)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de usuarios
        self._crear_tabla(layout)

        self.setLayout(layout)

    def _crear_encabezado(self, layout):
        """Crea el encabezado"""
        titulo = QLabel("Gestión de Usuarios")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_nuevo = QPushButton("Nuevo Usuario")
        btn_nuevo.clicked.connect(self._nuevo_usuario)
        btn_nuevo.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        layout_botones.addWidget(btn_nuevo)

        btn_editar = QPushButton("Editar Usuario")
        btn_editar.clicked.connect(self._editar_usuario)
        btn_editar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
        layout_botones.addWidget(btn_editar)

        btn_eliminar = QPushButton("Eliminar Usuario")
        btn_eliminar.clicked.connect(self._eliminar_usuario)
        btn_eliminar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
        layout_botones.addWidget(btn_eliminar)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_usuarios)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de usuarios"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Correo", "Rol"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        layout.addWidget(self.tabla)

    def cargar_usuarios(self):
        """Carga los usuarios en la tabla"""
        exito, mensaje, usuarios = UsuarioController.obtener_todos_usuarios()

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self.tabla.setRowCount(0)
        for usuario in usuarios:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(usuario.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(usuario.nombre))
            self.tabla.setItem(fila, 2, QTableWidgetItem(usuario.correo))
            self.tabla.setItem(fila, 3, QTableWidgetItem(usuario.rol))

    def _nuevo_usuario(self):
        """Abre el diálogo para crear un nuevo usuario"""
        dialogo = FormularioUsuarioDialog(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_usuarios()

    def _editar_usuario(self):
        """Edita el usuario seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un usuario")
            return

        id_usuario = int(self.tabla.item(fila, 0).text())
        dialogo = FormularioUsuarioDialog(self, id_usuario)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_usuarios()

    def _eliminar_usuario(self):
        """Elimina el usuario seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un usuario")
            return

        respuesta = QMessageBox.question(
            self, "Confirmar",
            "¿Está seguro de eliminar este usuario?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            id_usuario = int(self.tabla.item(fila, 0).text())
            exito, mensaje = UsuarioController.eliminar_usuario(id_usuario)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_usuarios()
            else:
                QMessageBox.warning(self, "Error", mensaje)


class FormularioUsuarioDialog(QDialog):
    """Diálogo para crear/editar usuarios"""

    def __init__(self, parent=None, id_usuario=None):
        super().__init__(parent)
        self.id_usuario = id_usuario
        self.inicializar_ui()

    def inicializar_ui(self):
        """Configura la interfaz del formulario"""
        self.setWindowTitle("Nuevo Usuario" if not self.id_usuario else "Editar Usuario")
        self.setMinimumWidth(400)

        layout = QFormLayout()

        self.input_nombre = QLineEdit()
        self.input_correo = QLineEdit()
        self.input_contraseña = QLineEdit()
        self.input_contraseña.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_confirmar = QLineEdit()
        self.input_confirmar.setEchoMode(QLineEdit.EchoMode.Password)
        self.combo_rol = QComboBox()
        self.combo_rol.addItems(["Administrador", "Vendedor"])

        layout.addRow("Nombre:", self.input_nombre)
        layout.addRow("Correo:", self.input_correo)
        layout.addRow("Contraseña:", self.input_contraseña)
        layout.addRow("Confirmar:", self.input_confirmar)
        layout.addRow("Rol:", self.combo_rol)

        # Botones
        layout_botones = QHBoxLayout()
        btn_guardar = QPushButton("Guardar")
        btn_guardar.clicked.connect(self._guardar)
        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.clicked.connect(self.reject)
        layout_botones.addWidget(btn_guardar)
        layout_botones.addWidget(btn_cancelar)
        layout.addRow(layout_botones)

        self.setLayout(layout)

    def _guardar(self):
        """Guarda el usuario"""
        if not self.id_usuario:
            exito, mensaje = UsuarioController.crear_usuario(
                self.input_nombre.text(),
                self.input_correo.text(),
                self.input_contraseña.text(),
                self.input_confirmar.text(),
                self.combo_rol.currentText()
            )
        else:
            exito, mensaje = UsuarioController.actualizar_usuario(
                self.id_usuario,
                self.input_nombre.text() or None,
                self.input_correo.text() or None,
                self.input_contraseña.text() or None,
                self.input_confirmar.text() or None,
                self.combo_rol.currentText()
            )

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
