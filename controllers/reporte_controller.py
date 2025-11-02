"""
Controlador de Reportes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query
from controllers.usuario_controller import UsuarioController
from datetime import datetime, date, timedelta


class ReporteController:
    """Controlador para gestionar reportes y estadísticas"""

    @classmethod
    def obtener_kpis_dashboard(cls):
        """Obtiene los KPIs principales para el dashboard"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", None

        try:
            hoy = date.today()
            inicio_semana = hoy - timedelta(days=hoy.weekday())
            inicio_mes = hoy.replace(day=1)

            kpis = {
                'ventas_hoy': cls._obtener_ventas_periodo(hoy, hoy),
                'ventas_semana': cls._obtener_ventas_periodo(inicio_semana, hoy),
                'ventas_mes': cls._obtener_ventas_periodo(inicio_mes, hoy),
                'total_clientes': cls._obtener_total_clientes(),
                'proximos_viajes': cls._obtener_proximos_viajes_count(),
                'asientos_vendidos_hoy': cls._obtener_asientos_vendidos(hoy, hoy),
                'top_rutas': cls._obtener_top_rutas(inicio_mes, hoy, 5),
                'ventas_por_metodo_pago': cls._obtener_ventas_por_metodo_pago(inicio_mes, hoy)
            }

            return True, "", kpis

        except Exception as e:
            print(f"Error al obtener KPIs: {e}")
            return False, str(e), None

    @classmethod
    def _obtener_ventas_periodo(cls, fecha_inicio, fecha_fin):
        """Obtiene el total de ventas en un periodo"""
        try:
            query = """
                SELECT
                    COUNT(*) as cantidad,
                    COALESCE(SUM(precio_venta), 0) as total
                FROM ventas
                WHERE fecha_venta BETWEEN %s AND %s
                  AND estado = 'Vendido'
            """
            resultado = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchone=True)

            if resultado:
                return {
                    'cantidad': resultado[0],
                    'total': float(resultado[1])
                }
            return {'cantidad': 0, 'total': 0.0}

        except Exception as e:
            print(f"Error al obtener ventas periodo: {e}")
            return {'cantidad': 0, 'total': 0.0}

    @classmethod
    def _obtener_total_clientes(cls):
        """Obtiene el total de clientes registrados"""
        try:
            query = "SELECT COUNT(*) FROM clientes"
            resultado = ejecutar_query(query, fetchone=True)
            return resultado[0] if resultado else 0

        except Exception as e:
            print(f"Error al obtener total clientes: {e}")
            return 0

    @classmethod
    def _obtener_proximos_viajes_count(cls):
        """Obtiene la cantidad de próximos viajes programados"""
        try:
            query = """
                SELECT COUNT(*)
                FROM viajes
                WHERE estado IN ('Programado', 'En Curso')
                  AND fecha_salida >= CURRENT_DATE
            """
            resultado = ejecutar_query(query, fetchone=True)
            return resultado[0] if resultado else 0

        except Exception as e:
            print(f"Error al obtener próximos viajes: {e}")
            return 0

    @classmethod
    def _obtener_asientos_vendidos(cls, fecha_inicio, fecha_fin):
        """Obtiene la cantidad de asientos vendidos"""
        try:
            query = """
                SELECT COUNT(*)
                FROM ventas
                WHERE fecha_venta BETWEEN %s AND %s
                  AND estado = 'Vendido'
            """
            resultado = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchone=True)
            return resultado[0] if resultado else 0

        except Exception as e:
            print(f"Error al obtener asientos vendidos: {e}")
            return 0

    @classmethod
    def _obtener_top_rutas(cls, fecha_inicio, fecha_fin, limite=5):
        """Obtiene las rutas más vendidas"""
        try:
            query = """
                SELECT
                    r.origen,
                    r.destino,
                    COUNT(v.id) as cantidad,
                    SUM(v.precio_venta) as total
                FROM ventas v
                JOIN viajes vi ON v.id_viaje = vi.id
                JOIN rutas r ON vi.id_ruta = r.id
                WHERE v.fecha_venta BETWEEN %s AND %s
                  AND v.estado = 'Vendido'
                GROUP BY r.id, r.origen, r.destino
                ORDER BY cantidad DESC
                LIMIT %s
            """
            resultados = ejecutar_query(query, (fecha_inicio, fecha_fin, limite), fetchall=True)

            rutas = []
            if resultados:
                for fila in resultados:
                    rutas.append({
                        'ruta': f"{fila[0]} → {fila[1]}",
                        'cantidad': fila[2],
                        'total': float(fila[3])
                    })
            return rutas

        except Exception as e:
            print(f"Error al obtener top rutas: {e}")
            return []

    @classmethod
    def _obtener_ventas_por_metodo_pago(cls, fecha_inicio, fecha_fin):
        """Obtiene ventas agrupadas por método de pago"""
        try:
            query = """
                SELECT
                    metodo_pago,
                    COUNT(*) as cantidad,
                    SUM(precio_venta) as total
                FROM ventas
                WHERE fecha_venta BETWEEN %s AND %s
                  AND estado = 'Vendido'
                GROUP BY metodo_pago
                ORDER BY cantidad DESC
            """
            resultados = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchall=True)

            metodos = []
            if resultados:
                for fila in resultados:
                    metodos.append({
                        'metodo': fila[0],
                        'cantidad': fila[1],
                        'total': float(fila[2])
                    })
            return metodos

        except Exception as e:
            print(f"Error al obtener ventas por método pago: {e}")
            return []

    @classmethod
    def obtener_reporte_ventas(cls, fecha_inicio, fecha_fin):
        """Obtiene reporte detallado de ventas"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        try:
            query = """
                SELECT
                    v.numero_boleto,
                    v.fecha_venta,
                    v.hora_venta,
                    c.nombres || ' ' || c.apellidos as cliente,
                    c.numero_documento,
                    r.origen,
                    r.destino,
                    vi.fecha_salida,
                    a.nro_asiento,
                    v.precio_venta,
                    v.metodo_pago,
                    u.nombre as vendedor,
                    v.estado
                FROM ventas v
                JOIN clientes c ON v.id_cliente = c.id
                JOIN viajes vi ON v.id_viaje = vi.id
                JOIN rutas r ON vi.id_ruta = r.id
                JOIN asientos a ON v.id_asiento = a.id
                JOIN usuarios u ON v.id_vendedor = u.id
                WHERE v.fecha_venta BETWEEN %s AND %s
                ORDER BY v.fecha_venta DESC, v.hora_venta DESC
            """
            resultados = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchall=True)

            ventas = []
            if resultados:
                for fila in resultados:
                    ventas.append({
                        'numero_boleto': fila[0],
                        'fecha_venta': fila[1],
                        'hora_venta': fila[2],
                        'cliente': fila[3],
                        'documento': fila[4],
                        'origen': fila[5],
                        'destino': fila[6],
                        'fecha_viaje': fila[7],
                        'asiento': fila[8],
                        'precio': float(fila[9]),
                        'metodo_pago': fila[10],
                        'vendedor': fila[11],
                        'estado': fila[12]
                    })

            return True, "", ventas

        except Exception as e:
            print(f"Error al obtener reporte ventas: {e}")
            return False, str(e), []

    @classmethod
    def obtener_reporte_vendedores(cls, fecha_inicio, fecha_fin):
        """Obtiene reporte de rendimiento por vendedor"""
        if not UsuarioController.es_administrador():
            return False, "Solo administradores pueden ver este reporte", []

        try:
            query = """
                SELECT
                    u.nombre,
                    u.correo,
                    COUNT(v.id) as total_ventas,
                    COUNT(CASE WHEN v.estado = 'Vendido' THEN 1 END) as vendidos,
                    COUNT(CASE WHEN v.estado = 'Cancelado' THEN 1 END) as cancelados,
                    COALESCE(SUM(CASE WHEN v.estado = 'Vendido' THEN v.precio_venta ELSE 0 END), 0) as total_ingresos,
                    COALESCE(AVG(CASE WHEN v.estado = 'Vendido' THEN v.precio_venta END), 0) as ticket_promedio
                FROM usuarios u
                LEFT JOIN ventas v ON u.id = v.id_vendedor
                    AND v.fecha_venta BETWEEN %s AND %s
                WHERE u.rol = 'Vendedor'
                GROUP BY u.id, u.nombre, u.correo
                ORDER BY total_ingresos DESC
            """
            resultados = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchall=True)

            vendedores = []
            if resultados:
                for fila in resultados:
                    vendedores.append({
                        'nombre': fila[0],
                        'correo': fila[1],
                        'total_ventas': fila[2],
                        'vendidos': fila[3],
                        'cancelados': fila[4],
                        'total_ingresos': float(fila[5]),
                        'ticket_promedio': float(fila[6])
                    })

            return True, "", vendedores

        except Exception as e:
            print(f"Error al obtener reporte vendedores: {e}")
            return False, str(e), []

    @classmethod
    def obtener_ventas_diarias(cls, fecha_inicio, fecha_fin):
        """Obtiene ventas agrupadas por día (para gráficos)"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        try:
            query = """
                SELECT
                    fecha_venta,
                    COUNT(*) as cantidad,
                    SUM(precio_venta) as total
                FROM ventas
                WHERE fecha_venta BETWEEN %s AND %s
                  AND estado = 'Vendido'
                GROUP BY fecha_venta
                ORDER BY fecha_venta
            """
            resultados = ejecutar_query(query, (fecha_inicio, fecha_fin), fetchall=True)

            ventas_diarias = []
            if resultados:
                for fila in resultados:
                    ventas_diarias.append({
                        'fecha': fila[0],
                        'cantidad': fila[1],
                        'total': float(fila[2])
                    })

            return True, "", ventas_diarias

        except Exception as e:
            print(f"Error al obtener ventas diarias: {e}")
            return False, str(e), []

    @classmethod
    def obtener_estadisticas_rutas(cls, fecha_inicio, fecha_fin):
        """Obtiene estadísticas detalladas por ruta"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        try:
            query = """
                SELECT
                    r.origen,
                    r.destino,
                    COUNT(DISTINCT vi.id) as viajes_programados,
                    COUNT(v.id) as asientos_vendidos,
                    ve.capacidad as capacidad_promedio,
                    ROUND(COUNT(v.id)::numeric / NULLIF(COUNT(DISTINCT vi.id), 0) / NULLIF(ve.capacidad, 0) * 100, 2) as ocupacion_promedio,
                    COALESCE(SUM(v.precio_venta), 0) as ingresos
                FROM rutas r
                JOIN viajes vi ON r.id = vi.id_ruta
                JOIN vehiculos ve ON vi.id_vehiculo = ve.id
                LEFT JOIN ventas v ON vi.id = v.id_viaje
                    AND v.estado = 'Vendido'
                    AND v.fecha_venta BETWEEN %s AND %s
                WHERE vi.fecha_salida BETWEEN %s AND %s
                GROUP BY r.id, r.origen, r.destino, ve.capacidad
                ORDER BY ingresos DESC
            """
            resultados = ejecutar_query(query,
                (fecha_inicio, fecha_fin, fecha_inicio, fecha_fin),
                fetchall=True)

            estadisticas = []
            if resultados:
                for fila in resultados:
                    estadisticas.append({
                        'ruta': f"{fila[0]} → {fila[1]}",
                        'viajes_programados': fila[2],
                        'asientos_vendidos': fila[3],
                        'capacidad_promedio': fila[4],
                        'ocupacion_promedio': float(fila[5]) if fila[5] else 0.0,
                        'ingresos': float(fila[6])
                    })

            return True, "", estadisticas

        except Exception as e:
            print(f"Error al obtener estadísticas rutas: {e}")
            return False, str(e), []
