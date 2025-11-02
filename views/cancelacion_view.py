"""
Vista de Cancelación de Ventas
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                              QLabel, QLineEdit, QMessageBox, QGroupBox,
                              QFormLayout, QTextEdit, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from controllers.venta_controller import VentaController


class CancelacionView(QWidget):
    """Vista para cancelación de ventas"""

    def __init__(self):
        super().__init__()
        self.venta_actual = None
        self.inicializar_ui()

    def inicializar_ui(self):
        """Inicializa la interfaz de usuario"""
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Cancelación de Ventas")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(titulo)

        # Instrucciones
        instrucciones = QLabel(
            "Ingrese el número de boleto para buscar y cancelar una venta.\n"
            "Nota: Solo puede cancelar sus propias ventas (Vendedor) o todas las ventas (Administrador)."
        )
        instrucciones.setStyleSheet("color: #666; margin-bottom: 10px;")
        instrucciones.setWordWrap(True)
        layout.addWidget(instrucciones)

        # Sección de búsqueda
        grupo_busqueda = QGroupBox("Buscar Boleto")
        busqueda_layout = QHBoxLayout()

        self.txt_numero_boleto = QLineEdit()
        self.txt_numero_boleto.setPlaceholderText("Ej: COP-20250131-123456")
        self.txt_numero_boleto.returnPressed.connect(self.buscar_venta)

        btn_buscar = QPushButton("Buscar")
        btn_buscar.clicked.connect(self.buscar_venta)
        btn_buscar.setStyleSheet("background-color: #2196F3; color: white; padding: 8px 20px;")

        btn_limpiar = QPushButton("Limpiar")
        btn_limpiar.clicked.connect(self.limpiar)

        busqueda_layout.addWidget(QLabel("N° Boleto:"))
        busqueda_layout.addWidget(self.txt_numero_boleto)
        busqueda_layout.addWidget(btn_buscar)
        busqueda_layout.addWidget(btn_limpiar)
        busqueda_layout.addStretch()

        grupo_busqueda.setLayout(busqueda_layout)
        layout.addWidget(grupo_busqueda)

        # Sección de detalles de la venta
        self.grupo_detalles = QGroupBox("Detalles de la Venta")
        self.grupo_detalles.setVisible(False)
        detalles_layout = QVBoxLayout()

        # Estado de la venta
        self.label_estado = QLabel()
        self.label_estado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font_estado = QFont()
        font_estado.setPointSize(12)
        font_estado.setBold(True)
        self.label_estado.setFont(font_estado)
        detalles_layout.addWidget(self.label_estado)

        # Separador
        separador = QFrame()
        separador.setFrameShape(QFrame.Shape.HLine)
        separador.setFrameShadow(QFrame.Shadow.Sunken)
        detalles_layout.addWidget(separador)

        # Información en formulario
        form_layout = QFormLayout()

        self.label_numero = QLabel()
        form_layout.addRow("Número de boleto:", self.label_numero)

        self.label_cliente = QLabel()
        form_layout.addRow("Pasajero:", self.label_cliente)

        self.label_documento = QLabel()
        form_layout.addRow("Documento:", self.label_documento)

        self.label_ruta = QLabel()
        form_layout.addRow("Ruta:", self.label_ruta)

        self.label_fecha_viaje = QLabel()
        form_layout.addRow("Fecha de viaje:", self.label_fecha_viaje)

        self.label_hora_viaje = QLabel()
        form_layout.addRow("Hora de salida:", self.label_hora_viaje)

        self.label_asiento = QLabel()
        form_layout.addRow("Asiento:", self.label_asiento)

        self.label_vehiculo = QLabel()
        form_layout.addRow("Vehículo:", self.label_vehiculo)

        self.label_precio = QLabel()
        self.label_precio.setStyleSheet("font-weight: bold; font-size: 14px; color: #2196F3;")
        form_layout.addRow("Precio:", self.label_precio)

        self.label_metodo_pago = QLabel()
        form_layout.addRow("Método de pago:", self.label_metodo_pago)

        self.label_fecha_venta = QLabel()
        form_layout.addRow("Fecha de venta:", self.label_fecha_venta)

        self.label_vendedor = QLabel()
        form_layout.addRow("Vendedor:", self.label_vendedor)

        self.label_observaciones = QLabel()
        self.label_observaciones.setWordWrap(True)
        form_layout.addRow("Observaciones:", self.label_observaciones)

        detalles_layout.addLayout(form_layout)

        # Botón de cancelación
        botones_layout = QHBoxLayout()
        self.btn_cancelar_venta = QPushButton("Cancelar Venta")
        self.btn_cancelar_venta.setStyleSheet(
            "background-color: #f44336; color: white; padding: 10px 30px; font-weight: bold; font-size: 14px;"
        )
        self.btn_cancelar_venta.clicked.connect(self.cancelar_venta)
        botones_layout.addStretch()
        botones_layout.addWidget(self.btn_cancelar_venta)
        botones_layout.addStretch()
        detalles_layout.addLayout(botones_layout)

        self.grupo_detalles.setLayout(detalles_layout)
        layout.addWidget(self.grupo_detalles)

        layout.addStretch()
        self.setLayout(layout)

    def buscar_venta(self):
        """Busca una venta por número de boleto"""
        numero_boleto = self.txt_numero_boleto.text().strip()

        if not numero_boleto:
            QMessageBox.warning(self, "Error", "Ingrese un número de boleto")
            return

        # Buscar venta
        exito, mensaje, detalles = VentaController.buscar_venta_por_boleto(numero_boleto)

        if not exito or not detalles:
            QMessageBox.warning(self, "No Encontrado", mensaje or "No se encontró el boleto")
            self.limpiar()
            return

        # Mostrar detalles
        self.venta_actual = detalles
        self.mostrar_detalles(detalles)

    def mostrar_detalles(self, detalles):
        """Muestra los detalles de la venta"""
        # Estado
        estado = detalles['estado']
        self.label_estado.setText(f"ESTADO: {estado}")

        if estado == 'Vendido':
            self.label_estado.setStyleSheet(
                "background-color: #4CAF50; color: white; padding: 10px; border-radius: 5px;"
            )
            self.btn_cancelar_venta.setEnabled(True)
        elif estado == 'Cancelado':
            self.label_estado.setStyleSheet(
                "background-color: #f44336; color: white; padding: 10px; border-radius: 5px;"
            )
            self.btn_cancelar_venta.setEnabled(False)
        elif estado == 'Reservado':
            self.label_estado.setStyleSheet(
                "background-color: #FF9800; color: white; padding: 10px; border-radius: 5px;"
            )
            self.btn_cancelar_venta.setEnabled(True)

        # Información
        self.label_numero.setText(detalles['numero_boleto'])
        self.label_cliente.setText(f"{detalles['cliente_nombres']} {detalles['cliente_apellidos']}")
        self.label_documento.setText(detalles['cliente_documento'])
        self.label_ruta.setText(f"{detalles['origen']} → {detalles['destino']}")

        fecha_viaje = detalles['viaje_fecha'].strftime('%d/%m/%Y') if hasattr(detalles['viaje_fecha'], 'strftime') \
            else str(detalles['viaje_fecha'])
        self.label_fecha_viaje.setText(fecha_viaje)

        hora_viaje = detalles['viaje_hora'].strftime('%H:%M') if hasattr(detalles['viaje_hora'], 'strftime') \
            else str(detalles['viaje_hora'])
        self.label_hora_viaje.setText(hora_viaje)

        self.label_asiento.setText(f"N° {detalles['nro_asiento']} ({detalles['tipo_asiento']})")
        self.label_vehiculo.setText(f"{detalles['placa']} - {detalles['tipo_bus']}")
        self.label_precio.setText(f"Bs. {float(detalles['precio_venta']):.2f}")
        self.label_metodo_pago.setText(detalles['metodo_pago'])

        fecha_venta = detalles['fecha_venta'].strftime('%d/%m/%Y') if hasattr(detalles['fecha_venta'], 'strftime') \
            else str(detalles['fecha_venta'])
        hora_venta = detalles['hora_venta'].strftime('%H:%M:%S') if hasattr(detalles['hora_venta'], 'strftime') \
            else str(detalles['hora_venta'])
        self.label_fecha_venta.setText(f"{fecha_venta} {hora_venta}")

        self.label_vendedor.setText(detalles['vendedor'])
        self.label_observaciones.setText(detalles['observaciones'] or "Ninguna")

        # Mostrar grupo
        self.grupo_detalles.setVisible(True)

    def cancelar_venta(self):
        """Cancela la venta actual"""
        if not self.venta_actual:
            return

        if self.venta_actual['estado'] == 'Cancelado':
            QMessageBox.warning(self, "Error", "Esta venta ya está cancelada")
            return

        # Confirmar cancelación
        confirmacion = f"""
¿Está seguro que desea cancelar esta venta?

Boleto: {self.venta_actual['numero_boleto']}
Cliente: {self.venta_actual['cliente_nombres']} {self.venta_actual['cliente_apellidos']}
Ruta: {self.venta_actual['origen']} → {self.venta_actual['destino']}
Asiento: N° {self.venta_actual['nro_asiento']}
Precio: Bs. {float(self.venta_actual['precio_venta']):.2f}

Esta acción no se puede deshacer.
        """

        respuesta = QMessageBox.question(
            self,
            "Confirmar Cancelación",
            confirmacion,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if respuesta != QMessageBox.StandardButton.Yes:
            return

        # Cancelar
        exito, mensaje = VentaController.cancelar_venta(self.venta_actual['numero_boleto'])

        if exito:
            QMessageBox.information(self, "Éxito", mensaje)
            # Recargar detalles
            self.buscar_venta()
        else:
            QMessageBox.warning(self, "Error", mensaje)

    def limpiar(self):
        """Limpia el formulario"""
        self.txt_numero_boleto.clear()
        self.venta_actual = None
        self.grupo_detalles.setVisible(False)
