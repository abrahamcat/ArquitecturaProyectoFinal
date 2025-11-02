"""
Modelo Chofer
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class Chofer:
    """Modelo para gestionar choferes"""

    def __init__(self, id=None, nombre=None, ci=None, telefono=None, licencia_conducir=None):
        self.id = id
        self.nombre = nombre
        self.ci = ci
        self.telefono = telefono
        self.licencia_conducir = licencia_conducir

    @staticmethod
    def crear(nombre, ci, telefono, licencia_conducir):
        """
        Crea un nuevo chofer en la base de datos

        Args:
            nombre: Nombre completo del chofer
            ci: Cédula de Identidad (único)
            telefono: Teléfono del chofer
            licencia_conducir: Número de licencia de conducir

        Returns:
            ID del chofer creado o None si hay error
        """
        try:
            query = """
                INSERT INTO choferes (nombre, ci, telefono, licencia_conducir)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (nombre, ci, telefono, licencia_conducir),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear chofer: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_chofer):
        """
        Obtiene un chofer por su ID

        Args:
            id_chofer: ID del chofer

        Returns:
            Objeto Chofer o None si no existe
        """
        try:
            query = """
                SELECT id, nombre, ci, telefono, licencia_conducir
                FROM choferes
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_chofer,), fetchone=True)

            if resultado:
                return Chofer(
                    id=resultado[0],
                    nombre=resultado[1],
                    ci=resultado[2],
                    telefono=resultado[3],
                    licencia_conducir=resultado[4]
                )
            return None

        except Exception as e:
            print(f"Error al obtener chofer por ID: {e}")
            return None

    @staticmethod
    def obtener_por_ci(ci):
        """
        Obtiene un chofer por su CI

        Args:
            ci: Cédula de Identidad

        Returns:
            Objeto Chofer o None si no existe
        """
        try:
            query = """
                SELECT id, nombre, ci, telefono, licencia_conducir
                FROM choferes
                WHERE ci = %s
            """
            resultado = ejecutar_query(query, (ci,), fetchone=True)

            if resultado:
                return Chofer(
                    id=resultado[0],
                    nombre=resultado[1],
                    ci=resultado[2],
                    telefono=resultado[3],
                    licencia_conducir=resultado[4]
                )
            return None

        except Exception as e:
            print(f"Error al obtener chofer por CI: {e}")
            return None

    @staticmethod
    def buscar(criterio):
        """
        Busca choferes por nombre, CI o licencia

        Args:
            criterio: Texto a buscar

        Returns:
            Lista de objetos Chofer que coinciden
        """
        try:
            query = """
                SELECT id, nombre, ci, telefono, licencia_conducir
                FROM choferes
                WHERE LOWER(nombre) LIKE LOWER(%s)
                   OR ci LIKE %s
                   OR licencia_conducir LIKE %s
                ORDER BY nombre
            """
            patron = f"%{criterio}%"
            resultados = ejecutar_query(query, (patron, patron, patron), fetchall=True)

            choferes = []
            if resultados:
                for fila in resultados:
                    choferes.append(Chofer(
                        id=fila[0],
                        nombre=fila[1],
                        ci=fila[2],
                        telefono=fila[3],
                        licencia_conducir=fila[4]
                    ))
            return choferes

        except Exception as e:
            print(f"Error al buscar choferes: {e}")
            return []

    @staticmethod
    def obtener_todos():
        """
        Obtiene todos los choferes

        Returns:
            Lista de objetos Chofer
        """
        try:
            query = """
                SELECT id, nombre, ci, telefono, licencia_conducir
                FROM choferes
                ORDER BY nombre
            """
            resultados = ejecutar_query(query, fetchall=True)

            choferes = []
            if resultados:
                for fila in resultados:
                    choferes.append(Chofer(
                        id=fila[0],
                        nombre=fila[1],
                        ci=fila[2],
                        telefono=fila[3],
                        licencia_conducir=fila[4]
                    ))
            return choferes

        except Exception as e:
            print(f"Error al obtener todos los choferes: {e}")
            return []

    @staticmethod
    def actualizar(id_chofer, nombre=None, ci=None, telefono=None, licencia_conducir=None):
        """
        Actualiza un chofer existente

        Args:
            id_chofer: ID del chofer a actualizar
            nombre: Nuevo nombre (opcional)
            ci: Nuevo CI (opcional)
            telefono: Nuevo teléfono (opcional)
            licencia_conducir: Nueva licencia (opcional)

        Returns:
            True si se actualizó correctamente, False en caso contrario
        """
        try:
            campos = []
            valores = []

            if nombre is not None:
                campos.append("nombre = %s")
                valores.append(nombre)
            if ci is not None:
                campos.append("ci = %s")
                valores.append(ci)
            if telefono is not None:
                campos.append("telefono = %s")
                valores.append(telefono)
            if licencia_conducir is not None:
                campos.append("licencia_conducir = %s")
                valores.append(licencia_conducir)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_chofer)

            query = f"""
                UPDATE choferes
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar chofer: {e}")
            return False

    @staticmethod
    def eliminar(id_chofer):
        """
        Elimina un chofer de la base de datos

        Args:
            id_chofer: ID del chofer a eliminar

        Returns:
            True si se eliminó correctamente, False en caso contrario
        """
        try:
            query = "DELETE FROM choferes WHERE id = %s"
            ejecutar_query(query, (id_chofer,))
            return True

        except Exception as e:
            print(f"Error al eliminar chofer: {e}")
            return False

    @staticmethod
    def obtener_historial_viajes(id_chofer):
        """
        Obtiene el historial de viajes de un chofer

        Args:
            id_chofer: ID del chofer

        Returns:
            Lista de viajes realizados
        """
        try:
            query = """
                SELECT
                    v.id,
                    r.origen,
                    r.destino,
                    v.fecha_salida,
                    v.hora_salida,
                    v.estado,
                    vc.rol
                FROM viaje_choferes vc
                JOIN viajes v ON vc.id_viaje = v.id
                JOIN rutas r ON v.id_ruta = r.id
                WHERE vc.id_chofer = %s
                ORDER BY v.fecha_salida DESC, v.hora_salida DESC
                LIMIT 50
            """
            resultados = ejecutar_query(query, (id_chofer,), fetchall=True)

            viajes = []
            if resultados:
                for fila in resultados:
                    viajes.append({
                        'id_viaje': fila[0],
                        'origen': fila[1],
                        'destino': fila[2],
                        'fecha': fila[3],
                        'hora': fila[4],
                        'estado': fila[5],
                        'rol': fila[6]
                    })
            return viajes

        except Exception as e:
            print(f"Error al obtener historial de viajes: {e}")
            return []

    @staticmethod
    def verificar_disponibilidad(id_chofer, fecha, hora_salida):
        """
        Verifica si un chofer está disponible en una fecha/hora

        Args:
            id_chofer: ID del chofer
            fecha: Fecha del viaje
            hora_salida: Hora de salida

        Returns:
            True si está disponible, False en caso contrario
        """
        try:
            query = """
                SELECT COUNT(*)
                FROM viaje_choferes vc
                JOIN viajes v ON vc.id_viaje = v.id
                WHERE vc.id_chofer = %s
                AND v.fecha_salida = %s
                AND v.estado IN ('Programado', 'En Curso')
            """
            resultado = ejecutar_query(query, (id_chofer, fecha), fetchone=True)
            return resultado[0] == 0 if resultado else True

        except Exception as e:
            print(f"Error al verificar disponibilidad: {e}")
            return False

    def __repr__(self):
        return f"Chofer(id={self.id}, nombre='{self.nombre}', ci='{self.ci}')"
