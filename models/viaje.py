"""
Modelo Viaje
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query
from datetime import datetime, date


class Viaje:
    """Modelo para gestionar viajes programados"""

    ESTADOS = ['Programado', 'En Curso', 'Finalizado', 'Cancelado']

    def __init__(self, id=None, id_ruta=None, id_vehiculo=None, fecha_salida=None,
                 hora_salida=None, precio=None, estado=None):
        self.id = id
        self.id_ruta = id_ruta
        self.id_vehiculo = id_vehiculo
        self.fecha_salida = fecha_salida
        self.hora_salida = hora_salida
        self.precio = precio
        self.estado = estado

    @staticmethod
    def crear(id_ruta, id_vehiculo, fecha_salida, hora_salida, precio):
        """Crea un nuevo viaje"""
        try:
            query = """
                INSERT INTO viajes (id_ruta, id_vehiculo, fecha_salida, hora_salida, precio, estado)
                VALUES (%s, %s, %s, %s, %s, 'Programado')
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (id_ruta, id_vehiculo, fecha_salida, hora_salida, precio),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear viaje: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_viaje):
        """Obtiene un viaje por su ID"""
        try:
            query = """
                SELECT id, id_ruta, id_vehiculo, fecha_salida, hora_salida, precio, estado
                FROM viajes
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_viaje,), fetchone=True)

            if resultado:
                return Viaje(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener viaje: {e}")
            return None

    @staticmethod
    def obtener_todos():
        """Obtiene todos los viajes"""
        try:
            query = """
                SELECT v.id, v.id_ruta, v.id_vehiculo, v.fecha_salida, v.hora_salida,
                       v.precio, v.estado
                FROM viajes v
                ORDER BY v.fecha_salida DESC, v.hora_salida DESC
            """
            resultados = ejecutar_query(query, fetchall=True)

            viajes = []
            if resultados:
                for fila in resultados:
                    viajes.append(Viaje(*fila))
            return viajes

        except Exception as e:
            print(f"Error al obtener viajes: {e}")
            return []

    @staticmethod
    def obtener_proximos(limite=50):
        """Obtiene los próximos viajes programados"""
        try:
            query = """
                SELECT v.id, v.id_ruta, v.id_vehiculo, v.fecha_salida, v.hora_salida,
                       v.precio, v.estado
                FROM viajes v
                WHERE v.estado IN ('Programado', 'En Curso')
                AND v.fecha_salida >= CURRENT_DATE
                ORDER BY v.fecha_salida ASC, v.hora_salida ASC
                LIMIT %s
            """
            resultados = ejecutar_query(query, (limite,), fetchall=True)

            viajes = []
            if resultados:
                for fila in resultados:
                    viajes.append(Viaje(*fila))
            return viajes

        except Exception as e:
            print(f"Error al obtener próximos viajes: {e}")
            return []

    @staticmethod
    def obtener_con_detalles():
        """Obtiene viajes con información completa (ruta, vehículo)"""
        try:
            query = """
                SELECT
                    v.id, v.fecha_salida, v.hora_salida, v.precio, v.estado,
                    r.origen, r.destino, r.duracion_estimada_horas,
                    ve.placa, ve.tipo, ve.capacidad
                FROM viajes v
                JOIN rutas r ON v.id_ruta = r.id
                JOIN vehiculos ve ON v.id_vehiculo = ve.id
                WHERE v.fecha_salida >= CURRENT_DATE - INTERVAL '7 days'
                ORDER BY v.fecha_salida DESC, v.hora_salida DESC
            """
            resultados = ejecutar_query(query, fetchall=True)

            viajes_detalle = []
            if resultados:
                for fila in resultados:
                    viajes_detalle.append({
                        'id': fila[0],
                        'fecha_salida': fila[1],
                        'hora_salida': fila[2],
                        'precio': fila[3],
                        'estado': fila[4],
                        'origen': fila[5],
                        'destino': fila[6],
                        'duracion': fila[7],
                        'placa': fila[8],
                        'tipo_bus': fila[9],
                        'capacidad': fila[10]
                    })
            return viajes_detalle

        except Exception as e:
            print(f"Error al obtener viajes con detalles: {e}")
            return []

    @staticmethod
    def obtener_asientos_disponibles(id_viaje):
        """Obtiene los asientos disponibles de un viaje"""
        try:
            query = """
                SELECT a.id, a.nro_asiento, a.tipo, a.piso, a.fila, a.columna,
                       CASE
                           WHEN v.id IS NOT NULL THEN 'Vendido'
                           ELSE 'Disponible'
                       END as estado
                FROM viajes vi
                JOIN asientos a ON vi.id_vehiculo = a.id_vehiculo
                LEFT JOIN ventas v ON v.id_viaje = vi.id AND v.id_asiento = a.id
                                   AND v.estado IN ('Vendido', 'Reservado')
                WHERE vi.id = %s
                ORDER BY a.piso, a.fila, a.columna
            """
            resultados = ejecutar_query(query, (id_viaje,), fetchall=True)

            asientos = []
            if resultados:
                for fila in resultados:
                    asientos.append({
                        'id': fila[0],
                        'nro_asiento': fila[1],
                        'tipo': fila[2],
                        'piso': fila[3],
                        'fila': fila[4],
                        'columna': fila[5],
                        'estado': fila[6]
                    })
            return asientos

        except Exception as e:
            print(f"Error al obtener asientos disponibles: {e}")
            return []

    @staticmethod
    def actualizar(id_viaje, id_ruta=None, id_vehiculo=None, fecha_salida=None,
                   hora_salida=None, precio=None, estado=None):
        """Actualiza un viaje existente"""
        try:
            campos = []
            valores = []

            if id_ruta is not None:
                campos.append("id_ruta = %s")
                valores.append(id_ruta)
            if id_vehiculo is not None:
                campos.append("id_vehiculo = %s")
                valores.append(id_vehiculo)
            if fecha_salida is not None:
                campos.append("fecha_salida = %s")
                valores.append(fecha_salida)
            if hora_salida is not None:
                campos.append("hora_salida = %s")
                valores.append(hora_salida)
            if precio is not None:
                campos.append("precio = %s")
                valores.append(precio)
            if estado is not None:
                campos.append("estado = %s")
                valores.append(estado)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_viaje)

            query = f"""
                UPDATE viajes
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar viaje: {e}")
            return False

    @staticmethod
    def cancelar(id_viaje):
        """Cancela un viaje"""
        try:
            query = """
                UPDATE viajes
                SET estado = 'Cancelado', actualizado_en = CURRENT_TIMESTAMP
                WHERE id = %s
            """
            ejecutar_query(query, (id_viaje,))
            return True

        except Exception as e:
            print(f"Error al cancelar viaje: {e}")
            return False

    @staticmethod
    def eliminar(id_viaje):
        """Elimina un viaje"""
        try:
            query = "DELETE FROM viajes WHERE id = %s"
            ejecutar_query(query, (id_viaje,))
            return True

        except Exception as e:
            print(f"Error al eliminar viaje: {e}")
            return False

    def __repr__(self):
        return f"Viaje(id={self.id}, fecha={self.fecha_salida}, estado='{self.estado}')"
