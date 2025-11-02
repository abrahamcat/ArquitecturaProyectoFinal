"""
Modelo Ruta
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class Ruta:
    """Modelo para gestionar rutas interdepartamentales"""

    TIPOS_BUS = ['Normal', 'Semicama', 'Cama', 'Suite']
    ESTADOS = ['Activa', 'Inactiva']

    def __init__(self, id=None, descripcion=None, origen=None, destino=None,
                 tipo_bus=None, precio_base=None, duracion_estimada_horas=None, estado=None):
        self.id = id
        self.descripcion = descripcion
        self.origen = origen
        self.destino = destino
        self.tipo_bus = tipo_bus
        self.precio_base = precio_base
        self.duracion_estimada_horas = duracion_estimada_horas
        self.estado = estado

    @staticmethod
    def crear(descripcion, origen, destino, tipo_bus, precio_base, duracion_estimada_horas, estado='Activa'):
        """Crea una nueva ruta"""
        try:
            query = """
                INSERT INTO rutas (descripcion, origen, destino, tipo_bus,
                                  precio_base, duracion_estimada_horas, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (descripcion, origen, destino, tipo_bus, precio_base,
                 duracion_estimada_horas, estado),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear ruta: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_ruta):
        """Obtiene una ruta por su ID"""
        try:
            query = """
                SELECT id, descripcion, origen, destino, tipo_bus,
                       precio_base, duracion_estimada_horas, estado
                FROM rutas
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_ruta,), fetchone=True)

            if resultado:
                return Ruta(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener ruta: {e}")
            return None

    @staticmethod
    def obtener_todas():
        """Obtiene todas las rutas"""
        try:
            query = """
                SELECT id, descripcion, origen, destino, tipo_bus,
                       precio_base, duracion_estimada_horas, estado
                FROM rutas
                ORDER BY origen, destino
            """
            resultados = ejecutar_query(query, fetchall=True)

            rutas = []
            if resultados:
                for fila in resultados:
                    rutas.append(Ruta(*fila))
            return rutas

        except Exception as e:
            print(f"Error al obtener rutas: {e}")
            return []

    @staticmethod
    def obtener_activas():
        """Obtiene solo las rutas activas"""
        try:
            query = """
                SELECT id, descripcion, origen, destino, tipo_bus,
                       precio_base, duracion_estimada_horas, estado
                FROM rutas
                WHERE estado = 'Activa'
                ORDER BY origen, destino
            """
            resultados = ejecutar_query(query, fetchall=True)

            rutas = []
            if resultados:
                for fila in resultados:
                    rutas.append(Ruta(*fila))
            return rutas

        except Exception as e:
            print(f"Error al obtener rutas activas: {e}")
            return []

    @staticmethod
    def actualizar(id_ruta, descripcion=None, origen=None, destino=None,
                   tipo_bus=None, precio_base=None, duracion_estimada_horas=None, estado=None):
        """Actualiza una ruta existente"""
        try:
            campos = []
            valores = []

            if descripcion is not None:
                campos.append("descripcion = %s")
                valores.append(descripcion)
            if origen is not None:
                campos.append("origen = %s")
                valores.append(origen)
            if destino is not None:
                campos.append("destino = %s")
                valores.append(destino)
            if tipo_bus is not None:
                campos.append("tipo_bus = %s")
                valores.append(tipo_bus)
            if precio_base is not None:
                campos.append("precio_base = %s")
                valores.append(precio_base)
            if duracion_estimada_horas is not None:
                campos.append("duracion_estimada_horas = %s")
                valores.append(duracion_estimada_horas)
            if estado is not None:
                campos.append("estado = %s")
                valores.append(estado)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_ruta)

            query = f"""
                UPDATE rutas
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar ruta: {e}")
            return False

    @staticmethod
    def eliminar(id_ruta):
        """Elimina una ruta"""
        try:
            query = "DELETE FROM rutas WHERE id = %s"
            ejecutar_query(query, (id_ruta,))
            return True

        except Exception as e:
            print(f"Error al eliminar ruta: {e}")
            return False

    def __repr__(self):
        return f"Ruta(id={self.id}, '{self.origen}' → '{self.destino}')"
