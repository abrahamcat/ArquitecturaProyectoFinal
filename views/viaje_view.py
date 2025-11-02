"""
Vista de Viajes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                              QTableWidget, QTableWidgetItem, QLabel, QLineEdit,
                              QComboBox, QMessageBox, QDialog, QFormLayout,
                              QDateEdit, QTimeEdit, QDoubleSpinBox, QListWidget,
                              QGroupBox, QHeaderView, QAbstractItemView)
from PyQt6.QtCore import Qt, QDate, QTime
from PyQt6.QtGui import QColor
from controllers.viaje_controller import ViajeController
from controllers.ruta_controller import RutaController
from controllers.vehiculo_controller import VehiculoController
from controllers.chofer_controller import ChoferController
from datetime import datetime


class ViajeView(QWidget):
    """Vista para gestión de viajes (Admin)"""

    def __init__(self):
        super().__init__()
        self.inicializar_ui()
        self.cargar_datos()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Gestión de Viajes")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(titulo)

        # Botones superiores
        botones_layout = QHBoxLayout()
        self.btn_nuevo = QPushButton("Programar Nuevo Viaje")
        self.btn_nuevo.clicked.connect(self.mostrar_dialogo_nuevo)
        self.btn_actualizar = QPushButton("Actualizar")
        self.btn_actualizar.clicked.connect(self.cargar_datos)
        botones_layout.addWidget(self.btn_nuevo)
        botones_layout.addWidget(self.btn_actualizar)
        botones_layout.addStretch()
        layout.addLayout(botones_layout)

        # Filtros
        filtros_layout = QHBoxLayout()
        filtros_layout.addWidget(QLabel("Estado:"))
        self.combo_estado = QComboBox()
        self.combo_estado.addItems(["Todos", "Programado", "En Curso", "Completado", "Cancelado"])
        self.combo_estado.currentTextChanged.connect(self.filtrar_viajes)
        filtros_layout.addWidget(self.combo_estado)
        filtros_layout.addStretch()
        layout.addLayout(filtros_layout)

        # Tabla de viajes
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(8)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Ruta", "Fecha", "Hora", "Vehículo", "Precio (Bs)", "Estado", "Acciones"
        ])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        layout.addWidget(self.tabla)

        self.setLayout(layout)

    def cargar_datos(self):
        """Carga los viajes en la tabla"""
        exito, mensaje, viajes = ViajeController.obtener_todos_viajes()

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        self.viajes_data = viajes
        self.filtrar_viajes()

    def filtrar_viajes(self):
        """Filtra los viajes según el estado seleccionado"""
        estado_filtro = self.combo_estado.currentText()

        if estado_filtro == "Todos":
            viajes_filtrados = self.viajes_data if hasattr(self, 'viajes_data') else []
        else:
            viajes_filtrados = [v for v in self.viajes_data if v['estado'] == estado_filtro] \
                if hasattr(self, 'viajes_data') else []

        self.tabla.setRowCount(len(viajes_filtrados))

        for fila, viaje in enumerate(viajes_filtrados):
            # ID
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(viaje['id'])))

            # Ruta
            ruta = f"{viaje['origen']} → {viaje['destino']}"
            self.tabla.setItem(fila, 1, QTableWidgetItem(ruta))

            # Fecha
            fecha_str = viaje['fecha_salida'].strftime('%d/%m/%Y') if hasattr(viaje['fecha_salida'], 'strftime') \
                else str(viaje['fecha_salida'])
            self.tabla.setItem(fila, 2, QTableWidgetItem(fecha_str))

            # Hora
            hora_str = viaje['hora_salida'].strftime('%H:%M') if hasattr(viaje['hora_salida'], 'strftime') \
                else str(viaje['hora_salida'])
            self.tabla.setItem(fila, 3, QTableWidgetItem(hora_str))

            # Vehículo
            vehiculo = f"{viaje['placa']} ({viaje['tipo_bus']})"
            self.tabla.setItem(fila, 4, QTableWidgetItem(vehiculo))

            # Precio
            precio_item = QTableWidgetItem(f"{float(viaje['precio']):.2f}")
            precio_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla.setItem(fila, 5, precio_item)

            # Estado
            estado_item = QTableWidgetItem(viaje['estado'])
            if viaje['estado'] == 'Programado':
                estado_item.setBackground(QColor(120, 150, 101))
            elif viaje['estado'] == 'En Curso':
                estado_item.setBackground(QColor(255, 245, 157))
            elif viaje['estado'] == 'Completado':
                estado_item.setBackground(QColor(207, 216, 220))
            elif viaje['estado'] == 'Cancelado':
                estado_item.setBackground(QColor(255, 205, 210))
            self.tabla.setItem(fila, 6, estado_item)

            # Botones de acciones
            acciones_widget = QWidget()
            acciones_layout = QHBoxLayout(acciones_widget)
            acciones_layout.setContentsMargins(4, 4, 4, 4)

            btn_detalles = QPushButton("Ver")
            btn_detalles.clicked.connect(lambda checked, v=viaje: self.ver_detalles(v))
            acciones_layout.addWidget(btn_detalles)

            if viaje['estado'] == 'Programado':
                btn_cancelar = QPushButton("Cancelar")
                btn_cancelar.clicked.connect(lambda checked, vid=viaje['id']: self.cancelar_viaje(vid))
                btn_cancelar.setStyleSheet("background-color: #f44336; color: white;")
                acciones_layout.addWidget(btn_cancelar)

            self.tabla.setCellWidget(fila, 7, acciones_widget)

    def mostrar_dialogo_nuevo(self):
        """Muestra el diálogo para crear un nuevo viaje"""
        dialogo = DialogoViaje(self)
        if dialogo.exec() == QDialog.DialogCode.Accepted:
            self.cargar_datos()

    def ver_detalles(self, viaje):
        """Muestra los detalles completos del viaje"""
        exito, mensaje, choferes = ViajeController.obtener_choferes_viaje(viaje['id'])

        detalles = f"""
DETALLES DEL VIAJE

ID: {viaje['id']}
Ruta: {viaje['origen']} → {viaje['destino']}
Fecha: {viaje['fecha_salida']}
Hora de salida: {viaje['hora_salida']}
Duración estimada: {viaje['duracion']} horas

Vehículo: {viaje['placa']} - {viaje['tipo_bus']}
Capacidad: {viaje['capacidad']} asientos

Precio: Bs. {float(viaje['precio']):.2f}
Estado: {viaje['estado']}

CHOFERES ASIGNADOS:
"""
        if exito and choferes:
            for chofer in choferes:
                detalles += f"\n• {chofer['nombre']} ({chofer['rol']}) - CI: {chofer['ci']}"
        else:
            detalles += "\nNo hay choferes asignados"

        QMessageBox.information(self, "Detalles del Viaje", detalles)

    def cancelar_viaje(self, id_viaje):
        """Cancela un viaje"""
        respuesta = QMessageBox.question(
            self,
            "Confirmar Cancelación",
            "¿Está seguro que desea cancelar este viaje?\n\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            exito, mensaje = ViajeController.cancelar_viaje(id_viaje)

            if exito:
                QMessageBox.information(self, "Éxito", mensaje)
                self.cargar_datos()
            else:
                QMessageBox.warning(self, "Error", mensaje)


class DialogoViaje(QDialog):
    """Diálogo para crear/editar viajes"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Programar Nuevo Viaje")
        self.setModal(True)
        self.resize(500, 600)
        self.inicializar_ui()

    def inicializar_ui(self):
        """Inicializa la interfaz del diálogo"""
        layout = QVBoxLayout()

        # Formulario
        form_layout = QFormLayout()

        # Ruta
        self.combo_ruta = QComboBox()
        exito, mensaje, rutas = RutaController.obtener_rutas_activas()
        self.rutas_data = {}
        if exito:
            for ruta in rutas:
                texto = f"{ruta.origen} → {ruta.destino} ({ruta.duracion_estimada_horas}h)"
                self.combo_ruta.addItem(texto)
                self.rutas_data[texto] = ruta
        form_layout.addRow("Ruta:", self.combo_ruta)

        # Vehículo
        self.combo_vehiculo = QComboBox()
        exito, mensaje, vehiculos = VehiculoController.obtener_por_estado('Activo')
        self.vehiculos_data = {}
        if exito:
            for vehiculo in vehiculos:
                texto = f"{vehiculo.placa} - {vehiculo.tipo} ({vehiculo.capacidad} asientos)"
                self.combo_vehiculo.addItem(texto)
                self.vehiculos_data[texto] = vehiculo
        form_layout.addRow("Vehículo:", self.combo_vehiculo)

        # Fecha de salida
        self.fecha_salida = QDateEdit()
        self.fecha_salida.setCalendarPopup(True)
        self.fecha_salida.setDate(QDate.currentDate())
        self.fecha_salida.setMinimumDate(QDate.currentDate())
        form_layout.addRow("Fecha de salida:", self.fecha_salida)

        # Hora de salida
        self.hora_salida = QTimeEdit()
        self.hora_salida.setTime(QTime(8, 0))
        self.hora_salida.setDisplayFormat("HH:mm")
        form_layout.addRow("Hora de salida:", self.hora_salida)

        # Precio
        self.precio = QDoubleSpinBox()
        self.precio.setRange(10, 5000)
        self.precio.setDecimals(2)
        self.precio.setValue(100)
        self.precio.setSuffix(" Bs")
        form_layout.addRow("Precio:", self.precio)

        layout.addLayout(form_layout)

        # Sección de choferes
        grupo_choferes = QGroupBox("Asignación de Choferes")
        choferes_layout = QVBoxLayout()

        choferes_layout.addWidget(QLabel("Chofer Principal:"))
        self.combo_principal = QComboBox()
        exito, mensaje, choferes = ChoferController.obtener_todos_choferes()
        self.choferes_data = {}
        if exito:
            for chofer in choferes:
                texto = f"{chofer.nombre} - CI: {chofer.ci}"
                self.combo_principal.addItem(texto)
                self.choferes_data[texto] = chofer
        choferes_layout.addWidget(self.combo_principal)

        choferes_layout.addWidget(QLabel("Chofer Acompañante (opcional):"))
        self.combo_acompañante = QComboBox()
        self.combo_acompañante.addItem("-- Ninguno --")
        if exito:
            for chofer in choferes:
                texto = f"{chofer.nombre} - CI: {chofer.ci}"
                self.combo_acompañante.addItem(texto)
        choferes_layout.addWidget(self.combo_acompañante)

        grupo_choferes.setLayout(choferes_layout)
        layout.addWidget(grupo_choferes)

        # Botones
        botones_layout = QHBoxLayout()
        btn_guardar = QPushButton("Programar Viaje")
        btn_guardar.clicked.connect(self.guardar)
        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.clicked.connect(self.reject)

        botones_layout.addWidget(btn_guardar)
        botones_layout.addWidget(btn_cancelar)
        layout.addLayout(botones_layout)

        self.setLayout(layout)

    def guardar(self):
        """Guarda el nuevo viaje"""
        # Obtener ruta seleccionada
        ruta_key = self.combo_ruta.currentText()
        if ruta_key not in self.rutas_data:
            QMessageBox.warning(self, "Error", "Debe seleccionar una ruta")
            return
        ruta = self.rutas_data[ruta_key]

        # Obtener vehículo seleccionado
        vehiculo_key = self.combo_vehiculo.currentText()
        if vehiculo_key not in self.vehiculos_data:
            QMessageBox.warning(self, "Error", "Debe seleccionar un vehículo")
            return
        vehiculo = self.vehiculos_data[vehiculo_key]

        # Obtener fecha y hora
        fecha = self.fecha_salida.date().toPyDate()
        hora = self.hora_salida.time().toString("HH:mm")

        # Obtener precio
        precio = self.precio.value()

        # Obtener choferes
        principal_key = self.combo_principal.currentText()
        if principal_key not in self.choferes_data:
            QMessageBox.warning(self, "Error", "Debe seleccionar un chofer principal")
            return

        choferes_ids = [(self.choferes_data[principal_key].id, 'Principal')]

        # Acompañante (opcional)
        acompañante_text = self.combo_acompañante.currentText()
        if acompañante_text != "-- Ninguno --":
            acompañante_key = acompañante_text
            if acompañante_key in self.choferes_data:
                if self.choferes_data[acompañante_key].id == self.choferes_data[principal_key].id:
                    QMessageBox.warning(self, "Error", "El chofer principal y acompañante no pueden ser el mismo")
                    return
                choferes_ids.append((self.choferes_data[acompañante_key].id, 'Acompañante'))

        # Crear viaje
        exito, mensaje, id_viaje = ViajeController.crear_viaje(
            ruta.id,
            vehiculo.id,
            fecha,
            hora,
            precio,
            choferes_ids
        )

        if exito:
            QMessageBox.information(self, "Éxito", f"{mensaje}\n\nID del viaje: {id_viaje}")
            self.accept()
        else:
            QMessageBox.warning(self, "Error", mensaje)
