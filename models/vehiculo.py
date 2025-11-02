"""
Modelo Vehículo
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class Vehiculo:
    """Modelo para gestionar vehículos"""

    # Tipos de vehículos permitidos
    TIPOS = ['Normal', 'Semicama', 'Cama', 'Suite']
    # Estados permitidos
    ESTADOS = ['Activo', 'Mantenimiento', 'Inactivo']

    def __init__(self, id=None, placa=None, capacidad=None, tipo=None,
                 estado=None, marca=None, modelo=None, año=None):
        self.id = id
        self.placa = placa
        self.capacidad = capacidad
        self.tipo = tipo
        self.estado = estado
        self.marca = marca
        self.modelo = modelo
        self.año = año

    @staticmethod
    def crear(placa, capacidad, tipo, estado, marca, modelo, año):
        """
        Crea un nuevo vehículo en la base de datos

        Args:
            placa: Placa del vehículo (única)
            capacidad: Número de asientos
            tipo: Tipo de bus (Normal, Semicama, Cama, Suite)
            estado: Estado (Activo, Mantenimiento, Inactivo)
            marca: Marca del vehículo
            modelo: Modelo del vehículo
            año: Año de fabricación

        Returns:
            ID del vehículo creado o None si hay error
        """
        try:
            query = """
                INSERT INTO vehiculos (placa, capacidad, tipo, estado, marca, modelo, año)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (placa, capacidad, tipo, estado, marca, modelo, año),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear vehículo: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_vehiculo):
        """Obtiene un vehículo por su ID"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_vehiculo,), fetchone=True)

            if resultado:
                return Vehiculo(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener vehículo: {e}")
            return None

    @staticmethod
    def obtener_por_placa(placa):
        """Obtiene un vehículo por su placa"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                WHERE placa = %s
            """
            resultado = ejecutar_query(query, (placa,), fetchone=True)

            if resultado:
                return Vehiculo(*resultado)
            return None

        except Exception as e:
            print(f"Error al obtener vehículo por placa: {e}")
            return None

    @staticmethod
    def buscar(criterio):
        """Busca vehículos por placa, marca o modelo"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                WHERE LOWER(placa) LIKE LOWER(%s)
                   OR LOWER(marca) LIKE LOWER(%s)
                   OR LOWER(modelo) LIKE LOWER(%s)
                ORDER BY placa
            """
            patron = f"%{criterio}%"
            resultados = ejecutar_query(query, (patron, patron, patron), fetchall=True)

            vehiculos = []
            if resultados:
                for fila in resultados:
                    vehiculos.append(Vehiculo(*fila))
            return vehiculos

        except Exception as e:
            print(f"Error al buscar vehículos: {e}")
            return []

    @staticmethod
    def obtener_todos():
        """Obtiene todos los vehículos"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                ORDER BY placa
            """
            resultados = ejecutar_query(query, fetchall=True)

            vehiculos = []
            if resultados:
                for fila in resultados:
                    vehiculos.append(Vehiculo(*fila))
            return vehiculos

        except Exception as e:
            print(f"Error al obtener vehículos: {e}")
            return []

    @staticmethod
    def obtener_por_estado(estado):
        """Obtiene vehículos por estado"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                WHERE estado = %s
                ORDER BY placa
            """
            resultados = ejecutar_query(query, (estado,), fetchall=True)

            vehiculos = []
            if resultados:
                for fila in resultados:
                    vehiculos.append(Vehiculo(*fila))
            return vehiculos

        except Exception as e:
            print(f"Error al obtener vehículos por estado: {e}")
            return []

    @staticmethod
    def obtener_por_tipo(tipo):
        """Obtiene vehículos por tipo"""
        try:
            query = """
                SELECT id, placa, capacidad, tipo, estado, marca, modelo, año
                FROM vehiculos
                WHERE tipo = %s
                ORDER BY placa
            """
            resultados = ejecutar_query(query, (tipo,), fetchall=True)

            vehiculos = []
            if resultados:
                for fila in resultados:
                    vehiculos.append(Vehiculo(*fila))
            return vehiculos

        except Exception as e:
            print(f"Error al obtener vehículos por tipo: {e}")
            return []

    @staticmethod
    def actualizar(id_vehiculo, placa=None, capacidad=None, tipo=None,
                   estado=None, marca=None, modelo=None, año=None):
        """Actualiza un vehículo existente"""
        try:
            campos = []
            valores = []

            if placa is not None:
                campos.append("placa = %s")
                valores.append(placa)
            if capacidad is not None:
                campos.append("capacidad = %s")
                valores.append(capacidad)
            if tipo is not None:
                campos.append("tipo = %s")
                valores.append(tipo)
            if estado is not None:
                campos.append("estado = %s")
                valores.append(estado)
            if marca is not None:
                campos.append("marca = %s")
                valores.append(marca)
            if modelo is not None:
                campos.append("modelo = %s")
                valores.append(modelo)
            if año is not None:
                campos.append("año = %s")
                valores.append(año)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_vehiculo)

            query = f"""
                UPDATE vehiculos
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar vehículo: {e}")
            return False

    @staticmethod
    def eliminar(id_vehiculo):
        """Elimina un vehículo de la base de datos"""
        try:
            query = "DELETE FROM vehiculos WHERE id = %s"
            ejecutar_query(query, (id_vehiculo,))
            return True

        except Exception as e:
            print(f"Error al eliminar vehículo: {e}")
            return False

    @staticmethod
    def verificar_disponibilidad(id_vehiculo, fecha):
        """Verifica si un vehículo está disponible en una fecha"""
        try:
            query = """
                SELECT COUNT(*)
                FROM viajes
                WHERE id_vehiculo = %s
                AND fecha_salida = %s
                AND estado IN ('Programado', 'En Curso')
            """
            resultado = ejecutar_query(query, (id_vehiculo, fecha), fetchone=True)
            return resultado[0] == 0 if resultado else True

        except Exception as e:
            print(f"Error al verificar disponibilidad: {e}")
            return False

    def __repr__(self):
        return f"Vehiculo(id={self.id}, placa='{self.placa}', tipo='{self.tipo}')"
