"""
Generador de PDFs para comprobantes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime
import qrcode
from io import BytesIO
import os


class PDFGenerator:
    """Generador de comprobantes de venta en PDF"""

    @staticmethod
    def generar_comprobante_multiple(detalles_ventas, ruta_destino=None):
        """
        Genera un comprobante de venta en PDF para múltiples asientos

        Args:
            detalles_ventas: Lista de diccionarios con la información de cada venta
                            o un solo diccionario para compatibilidad
            ruta_destino: Ruta donde guardar el PDF (opcional)

        Returns:
            Ruta del archivo generado
        """
        # Convertir a lista si es un solo diccionario (compatibilidad)
        if isinstance(detalles_ventas, dict):
            detalles_ventas = [detalles_ventas]

        # Tomar el primer elemento para datos comunes
        primer_detalle = detalles_ventas[0]

        if not ruta_destino:
            # Crear carpeta de comprobantes si no existe
            carpeta = "comprobantes"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)

            # Usar el primer número de boleto o crear uno compuesto
            fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"comprobante_{fecha_hora}_{primer_detalle['cliente_documento']}.pdf"
            ruta_destino = os.path.join(carpeta, nombre_archivo)

        # Crear PDF
        c = canvas.Canvas(ruta_destino, pagesize=letter)
        width, height = letter

        # Configurar página
        PDFGenerator._dibujar_encabezado(c, width, height)
        PDFGenerator._dibujar_info_boleto_multiple(c, detalles_ventas, width, height)
        PDFGenerator._dibujar_info_viaje_multiple(c, detalles_ventas, width, height)
        PDFGenerator._dibujar_info_cliente_multiple(c, detalles_ventas, width, height)
        PDFGenerator._dibujar_qr_multiple(c, detalles_ventas, width, height)
        PDFGenerator._dibujar_pie(c, width, height)

        c.save()
        return ruta_destino

    @staticmethod
    def generar_comprobante(detalles_venta, ruta_destino=None):
        """
        Genera un comprobante de venta en PDF (método legacy - redirige al nuevo)

        Args:
            detalles_venta: Diccionario con la información completa de la venta
            ruta_destino: Ruta donde guardar el PDF (opcional)

        Returns:
            Ruta del archivo generado
        """
        return PDFGenerator.generar_comprobante_multiple(detalles_venta, ruta_destino)

    @staticmethod
    def _dibujar_encabezado(c, width, height):
        """Dibuja el encabezado del comprobante"""
        # Título de la empresa
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(width / 2, height - 1 * inch, "EMPRESA COPACABANA")

        c.setFont("Helvetica", 12)
        c.drawCentredString(width / 2, height - 1.3 * inch,
                           "Transporte Interdepartamental")
        c.drawCentredString(width / 2, height - 1.5 * inch,
                           "Oruro - Bolivia")

        # Línea separadora
        c.setStrokeColor(colors.grey)
        c.line(0.75 * inch, height - 1.7 * inch, width - 0.75 * inch, height - 1.7 * inch)

    @staticmethod
    def _dibujar_info_boleto_multiple(c, detalles_ventas, width, height):
        """Dibuja la información del boleto para múltiples asientos"""
        y_pos = height - 2.2 * inch
        cantidad_asientos = len(detalles_ventas)

        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(width / 2, y_pos, "COMPROBANTE DE VENTA DE PASAJES")

        y_pos -= 0.4 * inch
        c.setFont("Helvetica-Bold", 12)

        if cantidad_asientos == 1:
            c.drawCentredString(width / 2, y_pos,
                               f"BOLETO N°: {detalles_ventas[0]['numero_boleto']}")
        else:
            c.drawCentredString(width / 2, y_pos,
                               f"VENTA MÚLTIPLE - {cantidad_asientos} PASAJES")

        y_pos -= 0.3 * inch
        c.setFont("Helvetica", 10)
        fecha_hora = f"{detalles_ventas[0]['fecha_venta']} {detalles_ventas[0]['hora_venta']}"
        c.drawCentredString(width / 2, y_pos,
                           f"Fecha de emisión: {fecha_hora}")

    @staticmethod
    def _dibujar_info_viaje_multiple(c, detalles_ventas, width, height):
        """Dibuja la información del viaje para múltiples asientos"""
        y_pos = height - 3.5 * inch
        x_left = 1 * inch
        primer_detalle = detalles_ventas[0]

        c.setFont("Helvetica-Bold", 12)
        c.drawString(x_left, y_pos, "INFORMACIÓN DEL VIAJE")

        c.setFont("Helvetica", 11)
        y_pos -= 0.25 * inch

        # Origen - Destino
        c.setFont("Helvetica-Bold", 11)
        ruta = f"{primer_detalle['origen']} → {primer_detalle['destino']}"
        c.drawString(x_left, y_pos, ruta)
        y_pos -= 0.2 * inch

        c.setFont("Helvetica", 10)
        c.drawString(x_left, y_pos,
                    f"Fecha de salida: {primer_detalle['viaje_fecha']} a las {primer_detalle['viaje_hora']}")
        y_pos -= 0.2 * inch

        c.drawString(x_left, y_pos,
                    f"Duración estimada: {primer_detalle['duracion']} horas")
        y_pos -= 0.2 * inch

        c.drawString(x_left, y_pos,
                    f"Tipo de bus: {primer_detalle['tipo_bus']}")
        y_pos -= 0.2 * inch

        c.drawString(x_left, y_pos,
                    f"Placa: {primer_detalle['placa']}")
        y_pos -= 0.3 * inch

        # Lista de asientos
        c.setFont("Helvetica-Bold", 11)
        c.drawString(x_left, y_pos, "ASIENTOS ASIGNADOS:")
        y_pos -= 0.2 * inch

        c.setFont("Helvetica", 10)

        # Mostrar asientos en una sola línea si son pocos, o en lista si son muchos
        if len(detalles_ventas) <= 5:
            asientos_texto = ", ".join([
                f"N° {d['nro_asiento']} ({d['tipo_asiento']})"
                for d in detalles_ventas
            ])
            c.drawString(x_left + 0.2 * inch, y_pos, asientos_texto)
            y_pos -= 0.2 * inch
        else:
            # Si son muchos asientos, listarlos en columnas
            asientos_por_linea = 3
            for i in range(0, len(detalles_ventas), asientos_por_linea):
                linea_asientos = detalles_ventas[i:i + asientos_por_linea]
                asientos_texto = ", ".join([
                    f"N° {d['nro_asiento']}"
                    for d in linea_asientos
                ])
                c.drawString(x_left + 0.2 * inch, y_pos, asientos_texto)
                y_pos -= 0.15 * inch

        # Dejar espacio adicional si hay muchos asientos
        if len(detalles_ventas) > 5:
            y_pos -= 0.2 * inch

    @staticmethod
    def _dibujar_info_cliente_multiple(c, detalles_ventas, width, height):
        """Dibuja la información del pasajero y detalles de la compra"""
        primer_detalle = detalles_ventas[0]

        # Ajustar posición según cantidad de asientos
        if len(detalles_ventas) <= 5:
            y_pos = height - 5.5 * inch
        else:
            y_pos = height - 6.0 * inch

        x_left = 1 * inch

        c.setFont("Helvetica-Bold", 12)
        c.drawString(x_left, y_pos, "INFORMACIÓN DEL PASAJERO")

        c.setFont("Helvetica", 10)
        y_pos -= 0.25 * inch

        nombre_completo = f"{primer_detalle['cliente_nombres']} {primer_detalle['cliente_apellidos']}"
        c.drawString(x_left, y_pos, f"Nombre: {nombre_completo}")
        y_pos -= 0.2 * inch

        c.drawString(x_left, y_pos, f"Documento: {primer_detalle['cliente_documento']}")
        y_pos -= 0.4 * inch

        # Detalles de la compra
        c.setFont("Helvetica-Bold", 12)
        c.drawString(x_left, y_pos, "DETALLE DE LA COMPRA")
        y_pos -= 0.25 * inch

        c.setFont("Helvetica", 10)

        # Cantidad de asientos
        cantidad = len(detalles_ventas)
        c.drawString(x_left, y_pos, f"Cantidad de pasajes: {cantidad}")
        y_pos -= 0.2 * inch

        # Precio unitario (asumiendo que todos tienen el mismo precio)
        precio_unitario = float(primer_detalle['precio_venta'])
        c.drawString(x_left, y_pos, f"Precio unitario: Bs. {precio_unitario:.2f}")
        y_pos -= 0.3 * inch

        # Precio total
        precio_total = sum(float(d['precio_venta']) for d in detalles_ventas)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(x_left, y_pos, f"TOTAL: Bs. {precio_total:.2f}")
        y_pos -= 0.25 * inch

        c.setFont("Helvetica", 10)
        c.drawString(x_left, y_pos, f"Método de pago: {primer_detalle['metodo_pago']}")

        # Vendedor
        y_pos -= 0.3 * inch
        c.drawString(x_left, y_pos, f"Vendedor: {primer_detalle['vendedor']}")

        # Números de boletos (solo si son múltiples)
        if cantidad > 1:
            y_pos -= 0.3 * inch
            c.setFont("Helvetica", 8)
            c.drawString(x_left, y_pos, "Números de boleto:")
            y_pos -= 0.15 * inch

            # Mostrar boletos en formato compacto
            boletos_por_linea = 2
            for i in range(0, len(detalles_ventas), boletos_por_linea):
                linea_boletos = detalles_ventas[i:i + boletos_por_linea]
                boletos_texto = " | ".join([d['numero_boleto'] for d in linea_boletos])
                c.drawString(x_left + 0.2 * inch, y_pos, boletos_texto)
                y_pos -= 0.12 * inch

    @staticmethod
    def _dibujar_qr_multiple(c, detalles_ventas, width, height):
        """Dibuja el código QR con información de la venta"""
        # Crear datos del QR con información resumida
        if len(detalles_ventas) == 1:
            qr_data = detalles_ventas[0]['numero_boleto']
        else:
            # Para múltiples asientos, crear un resumen
            primer_detalle = detalles_ventas[0]
            asientos = ",".join([str(d['nro_asiento']) for d in detalles_ventas])
            qr_data = f"{primer_detalle['cliente_documento']}|{primer_detalle['viaje_fecha']}|{asientos}"

        # Generar QR
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(qr_data)
        qr.make(fit=True)
        img_qr = qr.make_image(fill_color="black", back_color="white")

        # Guardar QR temporalmente
        buffer = BytesIO()
        img_qr.save(buffer, format='PNG')
        buffer.seek(0)

        # Dibujar QR en PDF
        qr_size = 1.2 * inch
        x_qr = width - 2 * inch

        # Ajustar posición según cantidad de asientos
        if len(detalles_ventas) <= 5:
            y_qr = height - 5.5 * inch
        else:
            y_qr = height - 6.0 * inch

        from reportlab.platypus import Image
        img = Image(buffer, width=qr_size, height=qr_size)
        img.drawOn(c, x_qr, y_qr)

        # Texto debajo del QR
        c.setFont("Helvetica", 10)
        c.drawCentredString(x_qr + qr_size / 2, y_qr - 0.2 * inch,
                           "Escanee para verificar")

    @staticmethod
    def _dibujar_pie(c, width, height):
        """Dibuja el pie de página"""
        y_pos = 1.5 * inch

        # Términos y condiciones
        c.setFont("Helvetica", 8)
        c.drawCentredString(width / 2, y_pos,
                           "TÉRMINOS Y CONDICIONES")
        y_pos -= 0.15 * inch

        c.setFont("Helvetica", 7)
        terminos = [
            "• Presentarse 30 minutos antes de la salida con documento de identidad",
            "• El boleto no es reembolsable, solo se permiten cambios con 24 horas de anticipación",
            "• El equipaje permitido es de 20kg por pasajero",
            "• Prohibido fumar, consumir bebidas alcohólicas o sustancias prohibidas"
        ]

        for termino in terminos:
            c.drawString(1 * inch, y_pos, termino)
            y_pos -= 0.12 * inch

        # Contacto
        y_pos -= 0.2 * inch
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(width / 2, y_pos,
                           "Teléfono: +591 2-5250000 | Email: info@copacabana.bo")

        # Mensaje final
        y_pos -= 0.3 * inch
        c.setFont("Helvetica-BoldOblique", 10)
        c.drawCentredString(width / 2, y_pos,
                           "¡Gracias por viajar con nosotros!")

        # Línea final
        c.setStrokeColor(colors.grey)
        c.line(0.75 * inch, 0.8 * inch, width - 0.75 * inch, 0.8 * inch)

