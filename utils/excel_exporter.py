"""
Exportador de Excel
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime
import os


class ExcelExporter:
    """Exportador de reportes a Excel"""

    @staticmethod
    def exportar_reporte_ventas(ventas, ruta_destino=None):
        """
        Exporta reporte de ventas a Excel

        Args:
            ventas: Lista de diccionarios con datos de ventas
            ruta_destino: Ruta donde guardar el archivo (opcional)

        Returns:
            Ruta del archivo generado
        """
        if not ruta_destino:
            carpeta = "reportes"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)
            fecha_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta_destino = os.path.join(carpeta, f"reporte_ventas_{fecha_str}.xlsx")

        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Reporte de Ventas"

        # Estilos
        header_fill = PatternFill(start_color="1976D2", end_color="1976D2", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True, size=11)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # Encabezado del documento
        ws['A1'] = "EMPRESA COPACABANA"
        ws['A1'].font = Font(bold=True, size=14)
        ws['A2'] = "Reporte de Ventas"
        ws['A2'].font = Font(size=12)
        ws['A3'] = f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
        ws['A3'].font = Font(size=10, italic=True)

        # Encabezados de columnas
        headers = [
            "N° Boleto", "Fecha Venta", "Hora", "Cliente", "Documento",
            "Origen", "Destino", "Fecha Viaje", "Asiento", "Precio (Bs)",
            "Método Pago", "Vendedor", "Estado"
        ]

        row = 5
        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=row, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border

        # Datos
        row = 6
        total_ventas = 0
        for venta in ventas:
            ws.cell(row=row, column=1, value=venta['numero_boleto']).border = border

            fecha_venta = venta['fecha_venta'].strftime('%d/%m/%Y') \
                if hasattr(venta['fecha_venta'], 'strftime') else str(venta['fecha_venta'])
            ws.cell(row=row, column=2, value=fecha_venta).border = border

            hora_venta = venta['hora_venta'].strftime('%H:%M:%S') \
                if hasattr(venta['hora_venta'], 'strftime') else str(venta['hora_venta'])
            ws.cell(row=row, column=3, value=hora_venta).border = border

            ws.cell(row=row, column=4, value=venta['cliente']).border = border
            ws.cell(row=row, column=5, value=venta['documento']).border = border
            ws.cell(row=row, column=6, value=venta['origen']).border = border
            ws.cell(row=row, column=7, value=venta['destino']).border = border

            fecha_viaje = venta['fecha_viaje'].strftime('%d/%m/%Y') \
                if hasattr(venta['fecha_viaje'], 'strftime') else str(venta['fecha_viaje'])
            ws.cell(row=row, column=8, value=fecha_viaje).border = border

            ws.cell(row=row, column=9, value=venta['asiento']).border = border

            precio_cell = ws.cell(row=row, column=10, value=venta['precio'])
            precio_cell.number_format = '#,##0.00'
            precio_cell.border = border
            precio_cell.alignment = Alignment(horizontal='right')

            ws.cell(row=row, column=11, value=venta['metodo_pago']).border = border
            ws.cell(row=row, column=12, value=venta['vendedor']).border = border

            estado_cell = ws.cell(row=row, column=13, value=venta['estado'])
            estado_cell.border = border
            if venta['estado'] == 'Vendido':
                estado_cell.fill = PatternFill(start_color="C8E6C9", end_color="C8E6C9", fill_type="solid")
                total_ventas += venta['precio']
            elif venta['estado'] == 'Cancelado':
                estado_cell.fill = PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid")

            row += 1

        # Totales
        row += 1
        ws.cell(row=row, column=9, value="TOTAL:").font = Font(bold=True)
        ws.cell(row=row, column=9).alignment = Alignment(horizontal='right')
        total_cell = ws.cell(row=row, column=10, value=total_ventas)
        total_cell.font = Font(bold=True)
        total_cell.number_format = '#,##0.00'
        total_cell.fill = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid")

        # Ajustar anchos de columna
        ws.column_dimensions['A'].width = 20
        ws.column_dimensions['B'].width = 12
        ws.column_dimensions['C'].width = 10
        ws.column_dimensions['D'].width = 25
        ws.column_dimensions['E'].width = 12
        ws.column_dimensions['F'].width = 15
        ws.column_dimensions['G'].width = 15
        ws.column_dimensions['H'].width = 12
        ws.column_dimensions['I'].width = 8
        ws.column_dimensions['J'].width = 12
        ws.column_dimensions['K'].width = 15
        ws.column_dimensions['L'].width = 20
        ws.column_dimensions['M'].width = 12

        # Guardar
        wb.save(ruta_destino)
        return ruta_destino

    @staticmethod
    def exportar_reporte_vendedores(vendedores, ruta_destino=None):
        """
        Exporta reporte de vendedores a Excel

        Args:
            vendedores: Lista de diccionarios con datos de vendedores
            ruta_destino: Ruta donde guardar el archivo (opcional)

        Returns:
            Ruta del archivo generado
        """
        if not ruta_destino:
            carpeta = "reportes"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)
            fecha_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta_destino = os.path.join(carpeta, f"reporte_vendedores_{fecha_str}.xlsx")

        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Reporte de Vendedores"

        # Estilos
        header_fill = PatternFill(start_color="1976D2", end_color="1976D2", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True, size=11)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # Encabezado del documento
        ws['A1'] = "EMPRESA COPACABANA"
        ws['A1'].font = Font(bold=True, size=14)
        ws['A2'] = "Reporte de Rendimiento por Vendedor"
        ws['A2'].font = Font(size=12)
        ws['A3'] = f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
        ws['A3'].font = Font(size=10, italic=True)

        # Encabezados de columnas
        headers = [
            "Vendedor", "Correo", "Total Ventas", "Vendidos",
            "Cancelados", "Total Ingresos (Bs)", "Ticket Promedio (Bs)"
        ]

        row = 5
        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=row, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border

        # Datos
        row = 6
        total_ingresos = 0
        for vendedor in vendedores:
            ws.cell(row=row, column=1, value=vendedor['nombre']).border = border
            ws.cell(row=row, column=2, value=vendedor['correo']).border = border
            ws.cell(row=row, column=3, value=vendedor['total_ventas']).border = border
            ws.cell(row=row, column=4, value=vendedor['vendidos']).border = border
            ws.cell(row=row, column=5, value=vendedor['cancelados']).border = border

            ingresos_cell = ws.cell(row=row, column=6, value=vendedor['total_ingresos'])
            ingresos_cell.number_format = '#,##0.00'
            ingresos_cell.border = border
            ingresos_cell.alignment = Alignment(horizontal='right')

            promedio_cell = ws.cell(row=row, column=7, value=vendedor['ticket_promedio'])
            promedio_cell.number_format = '#,##0.00'
            promedio_cell.border = border
            promedio_cell.alignment = Alignment(horizontal='right')

            total_ingresos += vendedor['total_ingresos']
            row += 1

        # Totales
        row += 1
        ws.cell(row=row, column=5, value="TOTAL:").font = Font(bold=True)
        ws.cell(row=row, column=5).alignment = Alignment(horizontal='right')
        total_cell = ws.cell(row=row, column=6, value=total_ingresos)
        total_cell.font = Font(bold=True)
        total_cell.number_format = '#,##0.00'
        total_cell.fill = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid")

        # Ajustar anchos de columna
        ws.column_dimensions['A'].width = 25
        ws.column_dimensions['B'].width = 30
        ws.column_dimensions['C'].width = 12
        ws.column_dimensions['D'].width = 10
        ws.column_dimensions['E'].width = 12
        ws.column_dimensions['F'].width = 18
        ws.column_dimensions['G'].width = 20

        # Guardar
        wb.save(ruta_destino)
        return ruta_destino

    @staticmethod
    def exportar_estadisticas_rutas(estadisticas, ruta_destino=None):
        """
        Exporta estadísticas de rutas a Excel

        Args:
            estadisticas: Lista de diccionarios con estadísticas de rutas
            ruta_destino: Ruta donde guardar el archivo (opcional)

        Returns:
            Ruta del archivo generado
        """
        if not ruta_destino:
            carpeta = "reportes"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)
            fecha_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta_destino = os.path.join(carpeta, f"estadisticas_rutas_{fecha_str}.xlsx")

        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Estadísticas de Rutas"

        # Estilos
        header_fill = PatternFill(start_color="1976D2", end_color="1976D2", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True, size=11)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # Encabezado del documento
        ws['A1'] = "EMPRESA COPACABANA"
        ws['A1'].font = Font(bold=True, size=14)
        ws['A2'] = "Estadísticas de Rutas"
        ws['A2'].font = Font(size=12)
        ws['A3'] = f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
        ws['A3'].font = Font(size=10, italic=True)

        # Encabezados de columnas
        headers = [
            "Ruta", "Viajes Programados", "Asientos Vendidos",
            "Capacidad Promedio", "Ocupación (%)", "Ingresos (Bs)"
        ]

        row = 5
        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=row, column=col)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border

        # Datos
        row = 6
        total_ingresos = 0
        for stat in estadisticas:
            ws.cell(row=row, column=1, value=stat['ruta']).border = border
            ws.cell(row=row, column=2, value=stat['viajes_programados']).border = border
            ws.cell(row=row, column=3, value=stat['asientos_vendidos']).border = border
            ws.cell(row=row, column=4, value=stat['capacidad_promedio']).border = border

            ocupacion_cell = ws.cell(row=row, column=5, value=stat['ocupacion_promedio'])
            ocupacion_cell.number_format = '0.00'
            ocupacion_cell.border = border
            ocupacion_cell.alignment = Alignment(horizontal='right')

            ingresos_cell = ws.cell(row=row, column=6, value=stat['ingresos'])
            ingresos_cell.number_format = '#,##0.00'
            ingresos_cell.border = border
            ingresos_cell.alignment = Alignment(horizontal='right')

            total_ingresos += stat['ingresos']
            row += 1

        # Totales
        row += 1
        ws.cell(row=row, column=5, value="TOTAL:").font = Font(bold=True)
        ws.cell(row=row, column=5).alignment = Alignment(horizontal='right')
        total_cell = ws.cell(row=row, column=6, value=total_ingresos)
        total_cell.font = Font(bold=True)
        total_cell.number_format = '#,##0.00'
        total_cell.fill = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid")

        # Ajustar anchos de columna
        ws.column_dimensions['A'].width = 25
        ws.column_dimensions['B'].width = 18
        ws.column_dimensions['C'].width = 18
        ws.column_dimensions['D'].width = 18
        ws.column_dimensions['E'].width = 15
        ws.column_dimensions['F'].width = 15

        # Guardar
        wb.save(ruta_destino)
        return ruta_destino
