"""
Vista de Ventas
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                              QTableWidget, QTableWidgetItem, QLabel, QLineEdit,
                              QComboBox, QMessageBox, QDialog, QFormLayout,
                              QGroupBox, QHeaderView, QAbstractItemView, QGridLayout,
                              QScrollArea, QSplitter, QFrame, QSpinBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QColor
from controllers.viaje_controller import ViajeController
from controllers.venta_controller import VentaController
from controllers.cliente_controller import ClienteController
from utils.pdf_generator import PDFGenerator
import os


class VentaView(QWidget):
    """Vista para venta de pasajes con mapa visual de asientos mejorado"""

    def __init__(self):
        super().__init__()
        self.viaje_seleccionado = None
        self.asientos_seleccionados = []  # Lista de asientos seleccionados
        self.cliente_seleccionado = None
        self.inicializar_ui()
        self.cargar_proximos_viajes()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Venta de Pasajes - Selección Múltiple")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px; color: #1976D2;")
        layout.addWidget(titulo)

        # Splitter para dividir viajes y detalles
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Panel izquierdo: Lista de viajes
        panel_viajes = self.crear_panel_viajes()
        splitter.addWidget(panel_viajes)

        # Panel derecho: Mapa de asientos y formulario de venta
        panel_venta = self.crear_panel_venta()
        splitter.addWidget(panel_venta)

        splitter.setSizes([400, 700])
        layout.addWidget(splitter)

        self.setLayout(layout)

    def crear_panel_viajes(self):
        """Crea el panel con la lista de viajes disponibles"""
        widget = QWidget()
        layout = QVBoxLayout()

        label_titulo = QLabel("Próximos Viajes Disponibles")
        label_titulo.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(label_titulo)

        # Botón actualizar
        btn_actualizar = QPushButton("🔄 Actualizar Lista")
        btn_actualizar.clicked.connect(self.cargar_proximos_viajes)
        layout.addWidget(btn_actualizar)

        # Tabla de viajes
        self.tabla_viajes = QTableWidget()
        self.tabla_viajes.setColumnCount(5)
        self.tabla_viajes.setHorizontalHeaderLabels([
            "Fecha", "Hora", "Ruta", "Precio (Bs)", "Asientos"
        ])
        self.tabla_viajes.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_viajes.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla_viajes.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla_viajes.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_viajes.itemSelectionChanged.connect(self.seleccionar_viaje)
        layout.addWidget(self.tabla_viajes)

        widget.setLayout(layout)
        return widget

    def crear_panel_venta(self):
        """Crea el panel de venta con mapa de asientos mejorado"""
        widget = QWidget()
        layout = QVBoxLayout()

        # Información del viaje seleccionado
        self.grupo_viaje = QGroupBox("📍 Información del Viaje")
        self.grupo_viaje.setStyleSheet("QGroupBox { font-weight: bold; }")
        viaje_layout = QVBoxLayout()
        self.label_info_viaje = QLabel("Seleccione un viaje de la lista")
        self.label_info_viaje.setStyleSheet("padding: 10px;")
        viaje_layout.addWidget(self.label_info_viaje)
        self.grupo_viaje.setLayout(viaje_layout)
        layout.addWidget(self.grupo_viaje)

        # Mapa de asientos
        self.grupo_asientos = QGroupBox("🚌 Mapa de Asientos - Selección Múltiple")
        self.grupo_asientos.setStyleSheet("QGroupBox { font-weight: bold; }")
        self.grupo_asientos.setVisible(False)
        asientos_scroll = QScrollArea()
        asientos_scroll.setWidgetResizable(True)
        self.widget_asientos = QWidget()
        self.layout_asientos = QVBoxLayout()
        self.widget_asientos.setLayout(self.layout_asientos)
        asientos_scroll.setWidget(self.widget_asientos)
        grupo_asientos_layout = QVBoxLayout()
        grupo_asientos_layout.addWidget(asientos_scroll)
        self.grupo_asientos.setLayout(grupo_asientos_layout)
        layout.addWidget(self.grupo_asientos)

        # Leyenda mejorada
        leyenda_layout = QHBoxLayout()
        leyenda_layout.addWidget(QLabel("Leyenda:"))

        lbl_disponible = QLabel("  ✓ Disponible  ")
        lbl_disponible.setStyleSheet("background-color: #4CAF50; color: white; padding: 5px; border-radius: 3px; font-weight: bold;")
        leyenda_layout.addWidget(lbl_disponible)

        lbl_seleccionado = QLabel("  ► Seleccionado  ")
        lbl_seleccionado.setStyleSheet("background-color: #2196F3; color: white; padding: 5px; border-radius: 3px; font-weight: bold;")
        leyenda_layout.addWidget(lbl_seleccionado)

        lbl_ocupado = QLabel("  ✕ Ocupado  ")
        lbl_ocupado.setStyleSheet("background-color: #f44336; color: white; padding: 5px; border-radius: 3px; font-weight: bold;")
        leyenda_layout.addWidget(lbl_ocupado)

        leyenda_layout.addStretch()
        layout.addLayout(leyenda_layout)

        # Formulario de venta
        self.grupo_venta = QGroupBox("💳 Datos de la Venta")
        self.grupo_venta.setStyleSheet("QGroupBox { font-weight: bold; }")
        self.grupo_venta.setVisible(False)
        form_layout = QFormLayout()

        # Cliente
        cliente_layout = QHBoxLayout()
        self.txt_buscar_cliente = QLineEdit()
        self.txt_buscar_cliente.setPlaceholderText("Ingrese CI o NIT del cliente")
        btn_buscar = QPushButton("🔍 Buscar")
        btn_buscar.clicked.connect(self.buscar_cliente)
        cliente_layout.addWidget(self.txt_buscar_cliente)
        cliente_layout.addWidget(btn_buscar)
        form_layout.addRow("Cliente:", cliente_layout)

        self.label_cliente = QLabel("No seleccionado")
        self.label_cliente.setStyleSheet("color: #666; font-style: italic;")
        form_layout.addRow("", self.label_cliente)

        # Asientos seleccionados
        self.label_asientos = QLabel("Ninguno")
        self.label_asientos.setStyleSheet("color: #2196F3; font-weight: bold;")
        form_layout.addRow("Asientos:", self.label_asientos)

        self.label_cantidad = QLabel("0")
        self.label_cantidad.setStyleSheet("color: #666;")
        form_layout.addRow("Cantidad:", self.label_cantidad)

        # Precio total
        self.label_precio_total = QLabel("Bs. 0.00")
        self.label_precio_total.setStyleSheet("font-size: 18px; font-weight: bold; color: #4CAF50;")
        form_layout.addRow("Precio Total:", self.label_precio_total)

        # Método de pago
        self.combo_pago = QComboBox()
        self.combo_pago.addItems(["Efectivo", "Tarjeta", "Transferencia", "QR"])
        form_layout.addRow("Método de pago:", self.combo_pago)

        # Observaciones
        self.txt_observaciones = QLineEdit()
        self.txt_observaciones.setPlaceholderText("Observaciones opcionales")
        form_layout.addRow("Observaciones:", self.txt_observaciones)

        self.grupo_venta.setLayout(form_layout)
        layout.addWidget(self.grupo_venta)

        # Botones de acción
        botones_layout = QHBoxLayout()

        self.btn_limpiar_asientos = QPushButton("🔄 Limpiar Asientos")
        self.btn_limpiar_asientos.clicked.connect(self.limpiar_seleccion_asientos)
        self.btn_limpiar_asientos.setEnabled(False)

        self.btn_vender = QPushButton("✓ Realizar Venta y Generar PDF")
        self.btn_vender.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px; font-weight: bold;")
        self.btn_vender.clicked.connect(self.realizar_venta)
        self.btn_vender.setEnabled(False)

        btn_limpiar = QPushButton("✕ Limpiar Todo")
        btn_limpiar.clicked.connect(self.limpiar_formulario)

        botones_layout.addWidget(self.btn_limpiar_asientos)
        botones_layout.addWidget(self.btn_vender)
        botones_layout.addWidget(btn_limpiar)
        layout.addLayout(botones_layout)

        widget.setLayout(layout)
        return widget

    def cargar_proximos_viajes(self):
        """Carga los próximos viajes disponibles"""
        exito, mensaje, viajes = ViajeController.obtener_proximos_viajes()

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        self.viajes_data = viajes
        self.tabla_viajes.setRowCount(len(viajes))

        for fila, viaje in enumerate(viajes):
            # Fecha
            fecha_str = viaje['fecha_salida'].strftime('%d/%m/%Y') if hasattr(viaje['fecha_salida'], 'strftime') \
                else str(viaje['fecha_salida'])
            self.tabla_viajes.setItem(fila, 0, QTableWidgetItem(fecha_str))

            # Hora
            hora_str = viaje['hora_salida'].strftime('%H:%M') if hasattr(viaje['hora_salida'], 'strftime') \
                else str(viaje['hora_salida'])
            self.tabla_viajes.setItem(fila, 1, QTableWidgetItem(hora_str))

            # Ruta
            ruta = f"{viaje['origen']} → {viaje['destino']}"
            self.tabla_viajes.setItem(fila, 2, QTableWidgetItem(ruta))

            # Precio
            precio_item = QTableWidgetItem(f"{float(viaje['precio']):.2f}")
            precio_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.tabla_viajes.setItem(fila, 3, precio_item)

            # Asientos disponibles (calculamos después)
            self.tabla_viajes.setItem(fila, 4, QTableWidgetItem("..."))

    def seleccionar_viaje(self):
        """Maneja la selección de un viaje"""
        seleccion = self.tabla_viajes.selectedItems()
        if not seleccion:
            return

        fila = seleccion[0].row()
        self.viaje_seleccionado = self.viajes_data[fila]

        # Actualizar información del viaje
        info = f"""
<b>Ruta:</b> {self.viaje_seleccionado['origen']} → {self.viaje_seleccionado['destino']}<br>
<b>Fecha:</b> {self.viaje_seleccionado['fecha_salida']}<br>
<b>Hora de salida:</b> {self.viaje_seleccionado['hora_salida']}<br>
<b>Vehículo:</b> {self.viaje_seleccionado['placa']} ({self.viaje_seleccionado['tipo_bus']})<br>
<b>Precio unitario:</b> Bs. {float(self.viaje_seleccionado['precio']):.2f}
        """
        self.label_info_viaje.setText(info)

        # Cargar asientos
        self.cargar_asientos()

        # Mostrar grupos
        self.grupo_asientos.setVisible(True)
        self.grupo_venta.setVisible(True)

        # Limpiar selección de asientos anterior
        self.asientos_seleccionados = []
        self.actualizar_info_asientos()
        self.validar_formulario()

    def cargar_asientos(self):
        """Carga el mapa visual de asientos mejorado"""
        if not self.viaje_seleccionado:
            return

        # Limpiar layout anterior
        while self.layout_asientos.count():
            child = self.layout_asientos.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        # Obtener asientos
        exito, mensaje, asientos = ViajeController.obtener_asientos_disponibles(
            self.viaje_seleccionado['id']
        )

        if not exito:
            QMessageBox.warning(self, "Error", mensaje)
            return

        # Guardar todos los asientos para referencia
        self.todos_asientos = asientos

        # Actualizar contador de asientos disponibles
        asientos_disponibles = sum(1 for a in asientos if a['estado'] == 'Disponible')
        fila_tabla = self.tabla_viajes.currentRow()
        if fila_tabla >= 0:
            self.tabla_viajes.setItem(fila_tabla, 4,
                QTableWidgetItem(f"{asientos_disponibles}/{len(asientos)}"))

        # Organizar asientos por piso, fila y columna
        asientos_por_piso = {}
        max_filas = 0
        max_columnas = 0

        for asiento in asientos:
            piso = asiento.get('piso', 1)
            if piso not in asientos_por_piso:
                asientos_por_piso[piso] = {}

            fila = asiento['fila']
            if fila not in asientos_por_piso[piso]:
                asientos_por_piso[piso][fila] = {}

            asientos_por_piso[piso][fila][asiento['columna']] = asiento

            max_filas = max(max_filas, fila)
            max_columnas = max(max_columnas, asiento['columna'])

        # Crear mapa para cada piso
        for piso in sorted(asientos_por_piso.keys()):
            # Título del piso
            if len(asientos_por_piso) > 1:
                label_piso = QLabel(f"━━━━━ PISO {piso} ━━━━━")
                label_piso.setAlignment(Qt.AlignmentFlag.AlignCenter)
                label_piso.setStyleSheet(
                    "font-weight: bold; font-size: 14px; margin-top: 10px; color: #1976D2;"
                )
                self.layout_asientos.addWidget(label_piso)

            # Grid para los asientos
            grid = QGridLayout()
            grid.setSpacing(8)
            grid.setHorizontalSpacing(12)

            # Agregar etiqueta "CHOFER" al inicio
            label_chofer = QLabel("🚗 CHOFER")
            label_chofer.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label_chofer.setStyleSheet(
                "background-color: #FFC107; color: white; padding: 10px; "
                "border-radius: 5px; font-weight: bold; border: 2px solid #F57C00;"
            )
            grid.addWidget(label_chofer, 0, 0, 1, max_columnas + 1)

            filas_piso = asientos_por_piso[piso]
            for fila in sorted(filas_piso.keys()):
                # Etiqueta de fila
                label_fila = QLabel(f"Fila {fila}")
                label_fila.setStyleSheet("font-weight: bold; color: #666;")
                label_fila.setAlignment(Qt.AlignmentFlag.AlignCenter)
                grid.addWidget(label_fila, fila + 1, max_columnas + 2)

                for columna in sorted(filas_piso[fila].keys()):
                    asiento = filas_piso[fila][columna]

                    # Agregar pasillo visual
                    columna_visual = columna
                    if max_columnas >= 4 and columna > max_columnas // 2:
                        columna_visual = columna + 1

                    # Botón de asiento mejorado
                    tipo_icono = "🪟" if asiento['tipo'] == 'Ventana' else "🚪"
                    btn = QPushButton(f"{asiento['nro_asiento']}\n{tipo_icono}")
                    btn.setFixedSize(QSize(70, 60))

                    # Verificar si está seleccionado
                    esta_seleccionado = any(a['id'] == asiento['id'] for a in self.asientos_seleccionados)

                    # Color según estado
                    if esta_seleccionado:
                        btn.setStyleSheet(
                            "QPushButton { background-color: #2196F3; color: white; font-weight: bold; "
                            "border: 3px solid #0D47A1; border-radius: 8px; }"
                            "QPushButton:hover { background-color: #1976D2; }"
                        )
                        btn.clicked.connect(lambda checked, a=asiento: self.deseleccionar_asiento(a))
                    elif asiento['estado'] == 'Disponible':
                        btn.setStyleSheet(
                            "QPushButton { background-color: #4CAF50; color: white; font-weight: bold; "
                            "border: 2px solid #2E7D32; border-radius: 8px; }"
                            "QPushButton:hover { background-color: #66BB6A; }"
                        )
                        btn.clicked.connect(lambda checked, a=asiento: self.seleccionar_asiento(a))
                    else:
                        btn.setStyleSheet(
                            "QPushButton { background-color: #f44336; color: white; "
                            "border: 2px solid #C62828; border-radius: 8px; }"
                        )
                        btn.setEnabled(False)

                    grid.addWidget(btn, fila + 1, columna_visual)

                # Agregar etiqueta de pasillo si es necesario
                if max_columnas >= 4:
                    label_pasillo = QLabel("🚶")
                    label_pasillo.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    label_pasillo.setStyleSheet("color: #999; background-color: #E0E0E0; padding: 5px; border-radius: 5px;")
                    grid.addWidget(label_pasillo, fila + 1, (max_columnas // 2) + 1)

            self.layout_asientos.addLayout(grid)

        self.layout_asientos.addStretch()

    def seleccionar_asiento(self, asiento):
        """Agrega un asiento a la selección"""
        if asiento not in self.asientos_seleccionados:
            self.asientos_seleccionados.append(asiento)
            self.actualizar_info_asientos()
            self.cargar_asientos()  # Recargar para actualizar colores
            self.validar_formulario()

    def deseleccionar_asiento(self, asiento):
        """Quita un asiento de la selección"""
        self.asientos_seleccionados = [a for a in self.asientos_seleccionados if a['id'] != asiento['id']]
        self.actualizar_info_asientos()
        self.cargar_asientos()  # Recargar para actualizar colores
        self.validar_formulario()

    def limpiar_seleccion_asientos(self):
        """Limpia la selección de asientos"""
        self.asientos_seleccionados = []
        self.actualizar_info_asientos()
        self.cargar_asientos()
        self.validar_formulario()

    def actualizar_info_asientos(self):
        """Actualiza la información de asientos seleccionados"""
        if not self.asientos_seleccionados:
            self.label_asientos.setText("Ninguno")
            self.label_cantidad.setText("0")
            self.label_precio_total.setText("Bs. 0.00")
            self.btn_limpiar_asientos.setEnabled(False)
        else:
            # Lista de números de asientos
            numeros = ", ".join([str(a['nro_asiento']) for a in self.asientos_seleccionados])
            self.label_asientos.setText(f"N° {numeros}")

            # Cantidad
            cantidad = len(self.asientos_seleccionados)
            self.label_cantidad.setText(str(cantidad))

            # Precio total
            if self.viaje_seleccionado:
                precio_unitario = float(self.viaje_seleccionado['precio'])
                precio_total = precio_unitario * cantidad
                self.label_precio_total.setText(f"Bs. {precio_total:.2f}")

            self.btn_limpiar_asientos.setEnabled(True)

    def buscar_cliente(self):
        """Busca un cliente por documento"""
        documento = self.txt_buscar_cliente.text().strip()

        if not documento:
            QMessageBox.warning(self, "Advertencia", "Ingrese el número de documento del cliente")
            return

        exito, mensaje, cliente = ClienteController.obtener_cliente_por_documento(documento)

        if not exito:
            respuesta = QMessageBox.question(
                self,
                "Cliente no encontrado",
                f"{mensaje}\n\n¿Desea registrar un nuevo cliente?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if respuesta == QMessageBox.StandardButton.Yes:
                from views.cliente_view import DialogoCliente
                dialogo = DialogoCliente(self, documento_inicial=documento)
                if dialogo.exec() == QDialog.DialogCode.Accepted:
                    # Buscar el cliente recién creado
                    exito, mensaje, cliente = ClienteController.obtener_cliente_por_documento(documento)
                    if exito:
                        self.cliente_seleccionado = cliente
                        self.label_cliente.setText(
                            f"<b>{cliente.nombres} {cliente.apellidos}</b><br>"
                            f"<small>CI/NIT: {cliente.numero_documento}</small>"
                        )
                        self.label_cliente.setStyleSheet("color: #4CAF50; padding: 5px;")
                        self.validar_formulario()
            return

        self.cliente_seleccionado = cliente
        self.label_cliente.setText(
            f"<b>{cliente.nombres} {cliente.apellidos}</b><br>"
            f"<small>CI/NIT: {cliente.numero_documento}</small>"
        )
        self.label_cliente.setStyleSheet("color: #4CAF50; padding: 5px;")
        self.validar_formulario()

    def validar_formulario(self):
        """Valida que todos los campos estén completos"""
        valido = (self.viaje_seleccionado is not None and
                  len(self.asientos_seleccionados) > 0 and
                  self.cliente_seleccionado is not None)

        self.btn_vender.setEnabled(valido)

    def realizar_venta(self):
        """Realiza la venta de múltiples asientos"""
        if not self.viaje_seleccionado or not self.asientos_seleccionados or not self.cliente_seleccionado:
            QMessageBox.warning(self, "Error", "Complete todos los campos")
            return

        # Calcular precio total
        precio_unitario = float(self.viaje_seleccionado['precio'])
        cantidad_asientos = len(self.asientos_seleccionados)
        precio_total = precio_unitario * cantidad_asientos

        # Crear lista de asientos
        lista_asientos = ", ".join([f"N° {a['nro_asiento']}" for a in self.asientos_seleccionados])

        # Confirmar venta
        confirmacion = f"""
¿Confirmar venta de {cantidad_asientos} pasaje(s)?

Cliente: {self.cliente_seleccionado.nombres} {self.cliente_seleccionado.apellidos}
CI/NIT: {self.cliente_seleccionado.numero_documento}

Ruta: {self.viaje_seleccionado['origen']} → {self.viaje_seleccionado['destino']}
Fecha: {self.viaje_seleccionado['fecha_salida']} {self.viaje_seleccionado['hora_salida']}

Asientos: {lista_asientos}
Precio unitario: Bs. {precio_unitario:.2f}
Precio total: Bs. {precio_total:.2f}

Método de pago: {self.combo_pago.currentText()}
        """

        respuesta = QMessageBox.question(
            self,
            "Confirmar Venta Múltiple",
            confirmacion,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta != QMessageBox.StandardButton.Yes:
            return

        # Realizar ventas para cada asiento
        ventas_exitosas = []
        ventas_fallidas = []

        for asiento in self.asientos_seleccionados:
            exito, mensaje, id_venta = VentaController.realizar_venta(
                self.viaje_seleccionado['id'],
                self.cliente_seleccionado.id,
                asiento['id'],
                precio_unitario,
                self.combo_pago.currentText(),
                self.txt_observaciones.text() or None
            )

            if exito:
                ventas_exitosas.append({'id': id_venta, 'asiento': asiento['nro_asiento']})
            else:
                ventas_fallidas.append({'asiento': asiento['nro_asiento'], 'error': mensaje})

        # Mostrar resultados
        if ventas_fallidas:
            errores = "\n".join([f"- Asiento {v['asiento']}: {v['error']}" for v in ventas_fallidas])
            QMessageBox.warning(
                self,
                "Algunas ventas fallaron",
                f"Se completaron {len(ventas_exitosas)} ventas exitosas.\n\nErrores:\n{errores}"
            )

        if ventas_exitosas:
            # Obtener detalles de todas las ventas para generar UN SOLO PDF
            detalles_todas_ventas = []

            for venta_info in ventas_exitosas:
                try:
                    exito_det, mensaje_det, detalles = VentaController.obtener_venta_completa(venta_info['id'])

                    if exito_det:
                        detalles_todas_ventas.append(detalles)
                except Exception as e:
                    print(f"Error al obtener detalles de venta {venta_info['id']}: {e}")

            # Generar UN SOLO PDF con todos los asientos
            ruta_pdf = None
            if detalles_todas_ventas:
                try:
                    ruta_pdf = PDFGenerator.generar_comprobante_multiple(detalles_todas_ventas)

                    # Mensaje de éxito
                    mensaje_exito = f"""
✅ Venta completada exitosamente!

Total de pasajes vendidos: {len(ventas_exitosas)}
Precio total: Bs. {precio_total:.2f}

Comprobante generado: 1 PDF
Asientos: {lista_asientos}
                    """

                    QMessageBox.information(self, "Venta Exitosa", mensaje_exito)

                    # Abrir PDF automáticamente
                    if os.path.exists(ruta_pdf):
                        try:
                            os.startfile(ruta_pdf)
                        except:
                            pass

                except Exception as e:
                    QMessageBox.warning(
                        self,
                        "Error al generar PDF",
                        f"Ventas realizadas correctamente pero error al generar comprobante:\n{str(e)}"
                    )

        # Limpiar y actualizar
        self.limpiar_formulario()
        self.cargar_proximos_viajes()

    def limpiar_formulario(self):
        """Limpia el formulario de venta"""
        self.viaje_seleccionado = None
        self.asientos_seleccionados = []
        self.cliente_seleccionado = None

        self.txt_buscar_cliente.clear()
        self.txt_observaciones.clear()
        self.label_cliente.setText("No seleccionado")
        self.label_cliente.setStyleSheet("color: #666; font-style: italic;")
        self.actualizar_info_asientos()
        self.combo_pago.setCurrentIndex(0)

        self.tabla_viajes.clearSelection()
        self.grupo_asientos.setVisible(False)
        self.grupo_venta.setVisible(False)
        self.label_info_viaje.setText("Seleccione un viaje de la lista")

        self.validar_formulario()
