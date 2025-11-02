"""
Modelo Venta
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query
from datetime import datetime, date
import random
import string


class Venta:
    """Modelo para gestionar ventas de pasajes"""

    ESTADOS = ['Vendido', 'Reservado', 'Cancelado']
    METODOS_PAGO = ['Efectivo', 'Tarjeta', 'Transferencia', 'QR']

    def __init__(self, id=None, numero_boleto=None, id_viaje=None, id_cliente=None,
                 id_asiento=None, precio_venta=None, fecha_venta=None, hora_venta=None,
                 id_vendedor=None, estado=None, metodo_pago=None, observaciones=None):
        self.id = id
        self.numero_boleto = numero_boleto
        self.id_viaje = id_viaje
        self.id_cliente = id_cliente
        self.id_asiento = id_asiento
        self.precio_venta = precio_venta
        self.fecha_venta = fecha_venta
        self.hora_venta = hora_venta
        self.id_vendedor = id_vendedor
        self.estado = estado
        self.metodo_pago = metodo_pago
        self.observaciones = observaciones

    @staticmethod
    def generar_numero_boleto():
        """Genera un número de boleto único"""
        fecha_str = datetime.now().strftime("%Y%m%d")
        random_str = ''.join(random.choices(string.digits, k=6))
        return f"COP-{fecha_str}-{random_str}"

    @staticmethod
    def crear(id_viaje, id_cliente, id_asiento, precio_venta, id_vendedor,
              metodo_pago, observaciones=None):
        """Crea una nueva venta de pasaje"""
        try:
            numero_boleto = Venta.generar_numero_boleto()
            fecha_venta = date.today()
            hora_venta = datetime.now().time()

            query = """
                INSERT INTO ventas (numero_boleto, id_viaje, id_cliente, id_asiento,
                                   precio_venta, fecha_venta, hora_venta, id_vendedor,
                                   estado, metodo_pago, observaciones)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'Vendido', %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (numero_boleto, id_viaje, id_cliente, id_asiento, precio_venta,
                 fecha_venta, hora_venta, id_vendedor, metodo_pago, observaciones),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear venta: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_venta):
        """Obtiene una venta por su ID"""
        try:
            query = """
                SELECT id, numero_boleto, id_viaje, id_cliente, id_asiento,
                       precio_venta, fecha_venta, hora_venta, id_vendedor,
                       estado, metodo_pago, observaciones
                FROM ventas
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_venta,), fetchone=True)

            if resultado:
                return Venta(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener venta: {e}")
            return None

    @staticmethod
    def obtener_por_boleto(numero_boleto):
        """Obtiene una venta por número de boleto"""
        try:
            query = """
                SELECT id, numero_boleto, id_viaje, id_cliente, id_asiento,
                       precio_venta, fecha_venta, hora_venta, id_vendedor,
                       estado, metodo_pago, observaciones
                FROM ventas
                WHERE numero_boleto = %s
            """
            resultado = ejecutar_query(query, (numero_boleto,), fetchone=True)

            if resultado:
                return Venta(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener venta por boleto: {e}")
            return None

    @staticmethod
    def obtener_con_detalles(id_venta):
        """Obtiene información completa de una venta"""
        try:
            query = """
                SELECT
                    v.numero_boleto, v.precio_venta, v.fecha_venta, v.hora_venta,
                    v.estado, v.metodo_pago, v.observaciones,
                    c.nombres, c.apellidos, c.numero_documento,
                    vi.fecha_salida, vi.hora_salida,
                    r.origen, r.destino, r.duracion_estimada_horas,
                    a.nro_asiento, a.tipo,
                    ve.placa, ve.tipo as tipo_bus,
                    u.nombre as vendedor
                FROM ventas v
                JOIN clientes c ON v.id_cliente = c.id
                JOIN viajes vi ON v.id_viaje = vi.id
                JOIN rutas r ON vi.id_ruta = r.id
                JOIN asientos a ON v.id_asiento = a.id
                JOIN vehiculos ve ON vi.id_vehiculo = ve.id
                JOIN usuarios u ON v.id_vendedor = u.id
                WHERE v.id = %s
            """
            resultado = ejecutar_query(query, (id_venta,), fetchone=True)

            if resultado:
                return {
                    'numero_boleto': resultado[0],
                    'precio_venta': resultado[1],
                    'fecha_venta': resultado[2],
                    'hora_venta': resultado[3],
                    'estado': resultado[4],
                    'metodo_pago': resultado[5],
                    'observaciones': resultado[6],
                    'cliente_nombres': resultado[7],
                    'cliente_apellidos': resultado[8],
                    'cliente_documento': resultado[9],
                    'viaje_fecha': resultado[10],
                    'viaje_hora': resultado[11],
                    'origen': resultado[12],
                    'destino': resultado[13],
                    'duracion': resultado[14],
                    'nro_asiento': resultado[15],
                    'tipo_asiento': resultado[16],
                    'placa': resultado[17],
                    'tipo_bus': resultado[18],
                    'vendedor': resultado[19]
                }
            return None

        except Exception as e:
            print(f"Error al obtener detalles de venta: {e}")
            return None

    @staticmethod
    def cancelar(id_venta, id_usuario_cancela):
        """Cancela una venta"""
        try:
            fecha_cancelacion = date.today()
            query = """
                UPDATE ventas
                SET estado = 'Cancelado',
                    fecha_cancelacion = %s,
                    cancelado_por = %s
                WHERE id = %s
            """
            ejecutar_query(query, (fecha_cancelacion, id_usuario_cancela, id_venta))
            return True

        except Exception as e:
            print(f"Error al cancelar venta: {e}")
            return False

    @staticmethod
    def obtener_por_vendedor(id_vendedor, limite=100):
        """Obtiene ventas de un vendedor específico"""
        try:
            query = """
                SELECT v.id, v.numero_boleto, v.fecha_venta, v.precio_venta,
                       v.estado, r.origen, r.destino
                FROM ventas v
                JOIN viajes vi ON v.id_viaje = vi.id
                JOIN rutas r ON vi.id_ruta = r.id
                WHERE v.id_vendedor = %s
                ORDER BY v.fecha_venta DESC, v.hora_venta DESC
                LIMIT %s
            """
            resultados = ejecutar_query(query, (id_vendedor, limite), fetchall=True)

            ventas = []
            if resultados:
                for fila in resultados:
                    ventas.append({
                        'id': fila[0],
                        'numero_boleto': fila[1],
                        'fecha_venta': fila[2],
                        'precio_venta': fila[3],
                        'estado': fila[4],
                        'origen': fila[5],
                        'destino': fila[6]
                    })
            return ventas

        except Exception as e:
            print(f"Error al obtener ventas por vendedor: {e}")
            return []

    def __repr__(self):
        return f"Venta(boleto='{self.numero_boleto}', estado='{self.estado}')"
