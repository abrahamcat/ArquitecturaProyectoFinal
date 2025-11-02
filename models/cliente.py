"""
Modelo Cliente
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class Cliente:
    """Modelo para gestionar clientes/pasajeros"""

    def __init__(self, id=None, nombres=None, apellidos=None, tipo_documento=None,
                 numero_documento=None, telefono=None):
        self.id = id
        self.nombres = nombres
        self.apellidos = apellidos
        self.tipo_documento = tipo_documento
        self.numero_documento = numero_documento
        self.telefono = telefono

    @property
    def nombre_completo(self):
        """Retorna el nombre completo del cliente"""
        return f"{self.nombres} {self.apellidos}"

    @staticmethod
    def crear(nombres, apellidos, tipo_documento, numero_documento, telefono=None):
        """
        Crea un nuevo cliente en la base de datos

        Args:
            nombres: Nombres del cliente
            apellidos: Apellidos del cliente
            tipo_documento: 'CI' o 'NIT'
            numero_documento: Número de documento (único)
            telefono: Teléfono del cliente (opcional)

        Returns:
            ID del cliente creado o None si hay error
        """
        try:
            query = """
                INSERT INTO clientes (nombres, apellidos, tipo_documento,
                                     numero_documento, telefono)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (nombres, apellidos, tipo_documento, numero_documento, telefono),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear cliente: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_cliente):
        """
        Obtiene un cliente por su ID

        Args:
            id_cliente: ID del cliente

        Returns:
            Objeto Cliente o None si no existe
        """
        try:
            query = """
                SELECT id, nombres, apellidos, tipo_documento,
                       numero_documento, telefono
                FROM clientes
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_cliente,), fetchone=True)

            if resultado:
                return Cliente(
                    id=resultado[0],
                    nombres=resultado[1],
                    apellidos=resultado[2],
                    tipo_documento=resultado[3],
                    numero_documento=resultado[4],
                    telefono=resultado[5]
                )
            return None

        except Exception as e:
            print(f"Error al obtener cliente por ID: {e}")
            return None

    @staticmethod
    def obtener_por_documento(numero_documento):
        """
        Obtiene un cliente por su número de documento

        Args:
            numero_documento: Número de documento del cliente

        Returns:
            Objeto Cliente o None si no existe
        """
        try:
            query = """
                SELECT id, nombres, apellidos, tipo_documento,
                       numero_documento, telefono
                FROM clientes
                WHERE numero_documento = %s
            """
            resultado = ejecutar_query(query, (numero_documento,), fetchone=True)

            if resultado:
                return Cliente(
                    id=resultado[0],
                    nombres=resultado[1],
                    apellidos=resultado[2],
                    tipo_documento=resultado[3],
                    numero_documento=resultado[4],
                    telefono=resultado[5]
                )
            return None

        except Exception as e:
            print(f"Error al obtener cliente por documento: {e}")
            return None

    @staticmethod
    def buscar(criterio):
        """
        Busca clientes por nombre, apellido, documento o teléfono

        Args:
            criterio: Texto a buscar

        Returns:
            Lista de objetos Cliente que coinciden
        """
        try:
            query = """
                SELECT id, nombres, apellidos, tipo_documento,
                       numero_documento, telefono
                FROM clientes
                WHERE LOWER(nombres) LIKE LOWER(%s)
                   OR LOWER(apellidos) LIKE LOWER(%s)
                   OR numero_documento LIKE %s
                   OR telefono LIKE %s
                ORDER BY apellidos, nombres
            """
            patron = f"%{criterio}%"
            resultados = ejecutar_query(
                query,
                (patron, patron, patron, patron),
                fetchall=True
            )

            clientes = []
            if resultados:
                for fila in resultados:
                    clientes.append(Cliente(
                        id=fila[0],
                        nombres=fila[1],
                        apellidos=fila[2],
                        tipo_documento=fila[3],
                        numero_documento=fila[4],
                        telefono=fila[5]
                    ))
            return clientes

        except Exception as e:
            print(f"Error al buscar clientes: {e}")
            return []

    @staticmethod
    def obtener_todos(limite=None):
        """
        Obtiene todos los clientes

        Args:
            limite: Número máximo de registros (opcional)

        Returns:
            Lista de objetos Cliente
        """
        try:
            query = """
                SELECT id, nombres, apellidos, tipo_documento,
                       numero_documento, telefono
                FROM clientes
                ORDER BY apellidos, nombres
            """
            if limite:
                query += f" LIMIT {limite}"

            resultados = ejecutar_query(query, fetchall=True)

            clientes = []
            if resultados:
                for fila in resultados:
                    clientes.append(Cliente(
                        id=fila[0],
                        nombres=fila[1],
                        apellidos=fila[2],
                        tipo_documento=fila[3],
                        numero_documento=fila[4],
                        telefono=fila[5]
                    ))
            return clientes

        except Exception as e:
            print(f"Error al obtener todos los clientes: {e}")
            return []

    @staticmethod
    def actualizar(id_cliente, nombres=None, apellidos=None, tipo_documento=None,
                   numero_documento=None, telefono=None):
        """
        Actualiza un cliente existente

        Args:
            id_cliente: ID del cliente a actualizar
            nombres: Nuevos nombres (opcional)
            apellidos: Nuevos apellidos (opcional)
            tipo_documento: Nuevo tipo de documento (opcional)
            numero_documento: Nuevo número de documento (opcional)
            telefono: Nuevo teléfono (opcional)

        Returns:
            True si se actualizó correctamente, False en caso contrario
        """
        try:
            campos = []
            valores = []

            if nombres is not None:
                campos.append("nombres = %s")
                valores.append(nombres)
            if apellidos is not None:
                campos.append("apellidos = %s")
                valores.append(apellidos)
            if tipo_documento is not None:
                campos.append("tipo_documento = %s")
                valores.append(tipo_documento)
            if numero_documento is not None:
                campos.append("numero_documento = %s")
                valores.append(numero_documento)
            if telefono is not None:
                campos.append("telefono = %s")
                valores.append(telefono)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_cliente)

            query = f"""
                UPDATE clientes
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar cliente: {e}")
            return False

    @staticmethod
    def eliminar(id_cliente):
        """
        Elimina un cliente de la base de datos

        Args:
            id_cliente: ID del cliente a eliminar

        Returns:
            True si se eliminó correctamente, False en caso contrario
        """
        try:
            query = "DELETE FROM clientes WHERE id = %s"
            ejecutar_query(query, (id_cliente,))
            return True

        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
            return False

    @staticmethod
    def obtener_estadisticas(id_cliente):
        """
        Obtiene estadísticas de compras de un cliente

        Args:
            id_cliente: ID del cliente

        Returns:
            dict con estadísticas del cliente
        """
        try:
            query = """
                SELECT
                    COUNT(*) as total_viajes,
                    COALESCE(SUM(precio_venta), 0) as monto_total,
                    COUNT(DISTINCT id_viaje) as viajes_unicos
                FROM ventas
                WHERE id_cliente = %s AND estado = 'Vendido'
            """
            resultado = ejecutar_query(query, (id_cliente,), fetchone=True)

            if resultado:
                return {
                    'total_viajes': resultado[0],
                    'monto_total': float(resultado[1]),
                    'viajes_unicos': resultado[2]
                }
            return {
                'total_viajes': 0,
                'monto_total': 0.0,
                'viajes_unicos': 0
            }

        except Exception as e:
            print(f"Error al obtener estadísticas del cliente: {e}")
            return {
                'total_viajes': 0,
                'monto_total': 0.0,
                'viajes_unicos': 0
            }

    def __repr__(self):
        return (f"Cliente(id={self.id}, nombre='{self.nombre_completo}', "
                f"doc='{self.numero_documento}')")
