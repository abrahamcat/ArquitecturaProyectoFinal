"""
Modelo Asiento
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class Asiento:
    """Modelo para gestionar asientos de vehículos"""

    TIPOS = ['Ventana', 'Pasillo']

    def __init__(self, id=None, id_vehiculo=None, nro_asiento=None,
                 tipo=None, piso=None, fila=None, columna=None):
        self.id = id
        self.id_vehiculo = id_vehiculo
        self.nro_asiento = nro_asiento
        self.tipo = tipo
        self.piso = piso
        self.fila = fila
        self.columna = columna

    @staticmethod
    def crear(id_vehiculo, nro_asiento, tipo, piso, fila, columna):
        """Crea un nuevo asiento"""
        try:
            query = """
                INSERT INTO asientos (id_vehiculo, nro_asiento, tipo, piso, fila, columna)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (id_vehiculo, nro_asiento, tipo, piso, fila, columna),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear asiento: {e}")
            return None

    @staticmethod
    def obtener_por_vehiculo(id_vehiculo):
        """Obtiene todos los asientos de un vehículo"""
        try:
            query = """
                SELECT id, id_vehiculo, nro_asiento, tipo, piso, fila, columna
                FROM asientos
                WHERE id_vehiculo = %s
                ORDER BY piso, fila, columna
            """
            resultados = ejecutar_query(query, (id_vehiculo,), fetchall=True)

            asientos = []
            if resultados:
                for fila in resultados:
                    asientos.append(Asiento(*fila))
            return asientos

        except Exception as e:
            print(f"Error al obtener asientos: {e}")
            return []

    @staticmethod
    def eliminar_por_vehiculo(id_vehiculo):
        """Elimina todos los asientos de un vehículo"""
        try:
            query = "DELETE FROM asientos WHERE id_vehiculo = %s"
            ejecutar_query(query, (id_vehiculo,))
            return True

        except Exception as e:
            print(f"Error al eliminar asientos: {e}")
            return False

    @staticmethod
    def generar_automatico(id_vehiculo, capacidad):
        """Genera asientos automáticamente según la capacidad"""
        try:
            # Eliminar asientos existentes
            Asiento.eliminar_por_vehiculo(id_vehiculo)

            # Configuración estándar: 4 asientos por fila
            asientos_por_fila = 4
            filas = (capacidad + asientos_por_fila - 1) // asientos_por_fila

            nro_asiento = 1
            for fila in range(1, filas + 1):
                for columna in range(1, asientos_por_fila + 1):
                    if nro_asiento > capacidad:
                        break

                    # Columnas 1 y 4 son ventana, 2 y 3 son pasillo
                    tipo = 'Ventana' if columna in [1, 4] else 'Pasillo'

                    # Piso 1 por defecto (se puede extender para buses de 2 pisos)
                    piso = 1

                    Asiento.crear(id_vehiculo, nro_asiento, tipo, piso, fila, columna)
                    nro_asiento += 1

            return True

        except Exception as e:
            print(f"Error al generar asientos automáticos: {e}")
            return False

    def __repr__(self):
        return f"Asiento(nro={self.nro_asiento}, tipo='{self.tipo}', piso={self.piso})"
