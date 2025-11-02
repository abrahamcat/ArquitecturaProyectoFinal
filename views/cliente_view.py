"""
Vista de Gestión de Clientes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QMessageBox, QHeaderView, QDialog, QLabel, QLineEdit,
    QComboBox, QFormLayout, QGroupBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.cliente_controller import ClienteController
from controllers.usuario_controller import UsuarioController


class ClienteView(QWidget):
    """Vista para gestionar clientes"""

    def __init__(self):
        super().__init__()
        self.usuario_actual = UsuarioController.obtener_usuario_actual()
        self.es_admin = UsuarioController.es_administrador()
        self.inicializar_ui()
        self.cargar_clientes()

    def inicializar_ui(self):
        """Configura la interfaz de usuario"""
        self.setWindowTitle("Gestión de Clientes")
        self.setMinimumSize(900, 600)

        layout = QVBoxLayout()

        # Encabezado
        self._crear_encabezado(layout)

        # Barra de búsqueda
        self._crear_barra_busqueda(layout)

        # Botones de acción
        self._crear_botones_accion(layout)

        # Tabla de clientes
        self._crear_tabla(layout)

        # Información adicional
        self._crear_info_adicional(layout)

        self.setLayout(layout)

    def _crear_encabezado(self, layout):
        """Crea el encabezado"""
        titulo = QLabel("Gestión de Clientes")
        titulo.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(titulo)

        if not self.es_admin:
            info = QLabel("Modo Consulta - Puede registrar nuevos clientes pero no editar ni eliminar")
            info.setStyleSheet("color: #FF9800; font-weight: bold; padding: 5px;")
            layout.addWidget(info)

    def _crear_barra_busqueda(self, layout):
        """Crea la barra de búsqueda"""
        grupo_busqueda = QGroupBox("Búsqueda de Clientes")
        layout_busqueda = QHBoxLayout()

        label_buscar = QLabel("Buscar:")
        layout_busqueda.addWidget(label_buscar)

        self.input_busqueda = QLineEdit()
        self.input_busqueda.setPlaceholderText("Nombre, apellido, documento o teléfono...")
        self.input_busqueda.textChanged.connect(self._buscar_clientes)
        layout_busqueda.addWidget(self.input_busqueda)

        btn_limpiar = QPushButton("Limpiar")
        btn_limpiar.clicked.connect(self._limpiar_busqueda)
        layout_busqueda.addWidget(btn_limpiar)

        grupo_busqueda.setLayout(layout_busqueda)
        layout.addWidget(grupo_busqueda)

    def _crear_botones_accion(self, layout):
        """Crea los botones de acción"""
        layout_botones = QHBoxLayout()

        btn_nuevo = QPushButton("Nuevo Cliente")
        btn_nuevo.clicked.connect(self._nuevo_cliente)
        btn_nuevo.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        layout_botones.addWidget(btn_nuevo)

        # Botones solo para administrador
        if self.es_admin:
            btn_editar = QPushButton("Editar Cliente")
            btn_editar.clicked.connect(self._editar_cliente)
            btn_editar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px;")
            layout_botones.addWidget(btn_editar)

            btn_eliminar = QPushButton("Eliminar Cliente")
            btn_eliminar.clicked.connect(self._eliminar_cliente)
            btn_eliminar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
            layout_botones.addWidget(btn_eliminar)

        btn_estadisticas = QPushButton("Ver Estadísticas")
        btn_estadisticas.clicked.connect(self._ver_estadisticas)
        btn_estadisticas.setStyleSheet("background-color: #9C27B0; color: white; padding: 8px;")
        layout_botones.addWidget(btn_estadisticas)

        layout_botones.addStretch()

        btn_actualizar = QPushButton("Actualizar")
        btn_actualizar.clicked.connect(self.cargar_clientes)
        layout_botones.addWidget(btn_actualizar)

        layout.addLayout(layout_botones)

    def _crear_tabla(self, layout):
        """Crea la tabla de clientes"""
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(6)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombres", "Apellidos", "Tipo Doc.", "Documento", "Teléfono"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setAlternatingRowColors(True)
        layout.addWidget(self.tabla)

    def _crear_info_adicional(self, layout):
        """Crea el área de información adicional"""
        self.label_info = QLabel("Total de clientes: 0")
        self.label_info.setFont(QFont("Arial", 9))
        self.label_info.setStyleSheet("color: #666;")
        layout.addWidget(self.label_info)

    def cargar_clientes(self):
        """Carga todos los clientes en la tabla"""
        exito, mensaje, clientes = ClienteController.obtener_todos_clientes(limite=1000)

        if not exito:
            QMessageBox.warning(self, "Advertencia", mensaje)
            return

        self._mostrar_clientes_en_tabla(clientes)

    def _buscar_clientes(self):
        """Busca clientes según el criterio ingresado"""
        criterio = self.input_busqueda.text().strip()

        if not criterio:
            self.cargar_clientes()
            return

        if len(criterio) < 2:
            return

        exito, mensaje, clientes = ClienteController.buscar_clientes(criterio)

        if exito:
            self._mostrar_clientes_en_tabla(clientes)
        else:
            self.label_info.setText("Ingrese al menos 2 caracteres para buscar")

    def _mostrar_clientes_en_tabla(self, clientes):
        """Muestra una lista de clientes en la tabla"""
        self.tabla.setRowCount(0)
        for cliente in clientes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(cliente.id)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(cliente.nombres))
            self.tabla.setItem(fila, 2, QTableWidgetItem(cliente.apellidos))
            self.tabla.setItem(fila, 3, QTableWidgetItem(cliente.tipo_documento))
            self.tabla.setItem(fila, 4, QTableWidgetItem(cliente.numero_documento))
            self.tabla.setItem(fila, 5, QTableWidgetItem(cliente.telefono or ""))

        self.label_info.setText(f"Total de clientes: {len(clientes)}")

    def _limpiar_busqueda(self):
        """Limpia la búsqueda y recarga todos los clientes"""
        self.input_busqueda.clear()
        self.cargar_clientes()

    def _nuevo_cliente(self):
        """Abre el diálogo para crear un nuevo cliente"""
        dialogo = FormularioClienteDialog(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_clientes()

    def _editar_cliente(self):
        """Edita el cliente seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un cliente")
            return

        id_cliente = int(self.tabla.item(fila, 0).text())
        dialogo = FormularioClienteDialog(self, id_cliente)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_clientes()

    def _eliminar_cliente(self):
        """Elimina el cliente seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un cliente")
            return

        nombre = f"{self.tabla.item(fila, 1).text()} {self.tabla.item(fila, 2).text()}"
        respuesta = QMessageBox.question(
            self, "Confirmar",
            f"¿Está seguro de eliminar al cliente {nombre}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            id_cliente = int(self.tabla.item(fila, 0).text())
            exito, mensaje = ClienteController.eliminar_cliente(id_cliente)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_clientes()
            else:
                QMessageBox.warning(self, "Error", mensaje)

    def _ver_estadisticas(self):
        """Muestra las estadísticas del cliente seleccionado"""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un cliente")
            return

        id_cliente = int(self.tabla.item(fila, 0).text())
        nombre = f"{self.tabla.item(fila, 1).text()} {self.tabla.item(fila, 2).text()}"

        exito, mensaje, stats = ClienteController.obtener_estadisticas_cliente(id_cliente)

        if exito:
            mensaje_stats = (
                f"Estadísticas de {nombre}\n\n"
                f"Total de viajes: {stats['total_viajes']}\n"
                f"Monto total gastado: Bs. {stats['monto_total']:.2f}\n"
                f"Viajes únicos: {stats['viajes_unicos']}"
            )
            QMessageBox.information(self, "Estadísticas del Cliente", mensaje_stats)


class FormularioClienteDialog(QDialog):
    """Diálogo para crear/editar clientes"""

    def __init__(self, parent=None, id_cliente=None):
        super().__init__(parent)
        self.id_cliente = id_cliente
        self.inicializar_ui()
        if id_cliente:
            self.cargar_datos()

    def inicializar_ui(self):
        """Configura la interfaz del formulario"""
        self.setWindowTitle("Nuevo Cliente" if not self.id_cliente else "Editar Cliente")
        self.setMinimumWidth(450)

        layout = QFormLayout()

        self.input_nombres = QLineEdit()
        self.input_apellidos = QLineEdit()

        self.combo_tipo_doc = QComboBox()
        self.combo_tipo_doc.addItems(["CI", "NIT"])

        self.input_documento = QLineEdit()
        self.input_documento.setPlaceholderText("Ej: 1234567-3OR o 1234567")

        self.input_telefono = QLineEdit()
        self.input_telefono.setPlaceholderText("Ej: 71234567 (opcional)")

        layout.addRow("Nombres:", self.input_nombres)
        layout.addRow("Apellidos:", self.input_apellidos)
        layout.addRow("Tipo de Documento:", self.combo_tipo_doc)
        layout.addRow("Número de Documento:", self.input_documento)
        layout.addRow("Teléfono:", self.input_telefono)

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
        """Carga los datos del cliente a editar"""
        from models.cliente import Cliente
        cliente = Cliente.obtener_por_id(self.id_cliente)
        if cliente:
            self.input_nombres.setText(cliente.nombres)
            self.input_apellidos.setText(cliente.apellidos)
            self.combo_tipo_doc.setCurrentText(cliente.tipo_documento)
            self.input_documento.setText(cliente.numero_documento)
            if cliente.telefono:
                self.input_telefono.setText(cliente.telefono)

    def _guardar(self):
        """Guarda el cliente"""
        if not self.id_cliente:
            # Crear nuevo
            exito, mensaje, id_cliente = ClienteController.crear_cliente(
                self.input_nombres.text().strip(),
                self.input_apellidos.text().strip(),
                self.combo_tipo_doc.currentText(),
                self.input_documento.text().strip(),
                self.input_telefono.text().strip() or None
            )
        else:
            # Actualizar
            exito, mensaje = ClienteController.actualizar_cliente(
                self.id_cliente,
                self.input_nombres.text().strip(),
                self.input_apellidos.text().strip(),
                self.combo_tipo_doc.currentText(),
                self.input_documento.text().strip(),
                self.input_telefono.text().strip() or None
            )

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
