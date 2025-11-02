"""
Modelo Usuario
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import bcrypt
from config.database import ejecutar_query, Database


class Usuario:
    """Modelo para gestionar usuarios del sistema"""

    def __init__(self, id=None, nombre=None, correo=None, contraseña=None, rol=None):
        self.id = id
        self.nombre = nombre
        self.correo = correo
        self.contraseña = contraseña
        self.rol = rol

    @staticmethod
    def crear(nombre, correo, contraseña, rol):
        """
        Crea un nuevo usuario en la base de datos

        Args:
            nombre: Nombre completo del usuario
            correo: Correo electrónico (único)
            contraseña: Contraseña en texto plano (se hasheará)
            rol: 'Administrador' o 'Vendedor'

        Returns:
            ID del usuario creado o None si hay error
        """
        try:
            # Hashear la contraseña
            contraseña_hash = Usuario._hashear_contraseña(contraseña)

            query = """
                INSERT INTO usuarios (nombre, correo, contraseña, rol)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (nombre, correo, contraseña_hash, rol),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al crear usuario: {e}")
            return None

    @staticmethod
    def obtener_por_id(id_usuario):
        """
        Obtiene un usuario por su ID

        Args:
            id_usuario: ID del usuario

        Returns:
            Objeto Usuario o None si no existe
        """
        try:
            query = """
                SELECT id, nombre, correo, contraseña, rol
                FROM usuarios
                WHERE id = %s
            """
            resultado = ejecutar_query(query, (id_usuario,), fetchone=True)

            if resultado:
                return Usuario(
                    id=resultado[0],
                    nombre=resultado[1],
                    correo=resultado[2],
                    contraseña=resultado[3],
                    rol=resultado[4]
                )
            return None

        except Exception as e:
            print(f"Error al obtener usuario por ID: {e}")
            return None

    @staticmethod
    def obtener_por_correo(correo):
        """
        Obtiene un usuario por su correo electrónico

        Args:
            correo: Correo electrónico del usuario

        Returns:
            Objeto Usuario o None si no existe
        """
        try:
            query = """
                SELECT id, nombre, correo, contraseña, rol
                FROM usuarios
                WHERE correo = %s
            """
            resultado = ejecutar_query(query, (correo,), fetchone=True)

            if resultado:
                return Usuario(
                    id=resultado[0],
                    nombre=resultado[1],
                    correo=resultado[2],
                    contraseña=resultado[3],
                    rol=resultado[4]
                )
            return None

        except Exception as e:
            print(f"Error al obtener usuario por correo: {e}")
            return None

    @staticmethod
    def obtener_todos():
        """
        Obtiene todos los usuarios del sistema

        Returns:
            Lista de objetos Usuario
        """
        try:
            query = """
                SELECT id, nombre, correo, contraseña, rol
                FROM usuarios
                ORDER BY nombre
            """
            resultados = ejecutar_query(query, fetchall=True)

            usuarios = []
            if resultados:
                for fila in resultados:
                    usuarios.append(Usuario(
                        id=fila[0],
                        nombre=fila[1],
                        correo=fila[2],
                        contraseña=fila[3],
                        rol=fila[4]
                    ))
            return usuarios

        except Exception as e:
            print(f"Error al obtener todos los usuarios: {e}")
            return []

    @staticmethod
    def actualizar(id_usuario, nombre=None, correo=None, contraseña=None, rol=None):
        """
        Actualiza un usuario existente

        Args:
            id_usuario: ID del usuario a actualizar
            nombre: Nuevo nombre (opcional)
            correo: Nuevo correo (opcional)
            contraseña: Nueva contraseña (opcional, se hasheará)
            rol: Nuevo rol (opcional)

        Returns:
            True si se actualizó correctamente, False en caso contrario
        """
        try:
            campos = []
            valores = []

            if nombre is not None:
                campos.append("nombre = %s")
                valores.append(nombre)
            if correo is not None:
                campos.append("correo = %s")
                valores.append(correo)
            if contraseña is not None:
                campos.append("contraseña = %s")
                valores.append(Usuario._hashear_contraseña(contraseña))
            if rol is not None:
                campos.append("rol = %s")
                valores.append(rol)

            if not campos:
                return False

            campos.append("actualizado_en = CURRENT_TIMESTAMP")
            valores.append(id_usuario)

            query = f"""
                UPDATE usuarios
                SET {', '.join(campos)}
                WHERE id = %s
            """

            ejecutar_query(query, tuple(valores))
            return True

        except Exception as e:
            print(f"Error al actualizar usuario: {e}")
            return False

    @staticmethod
    def eliminar(id_usuario):
        """
        Elimina un usuario de la base de datos

        Args:
            id_usuario: ID del usuario a eliminar

        Returns:
            True si se eliminó correctamente, False en caso contrario
        """
        try:
            query = "DELETE FROM usuarios WHERE id = %s"
            ejecutar_query(query, (id_usuario,))
            return True

        except Exception as e:
            print(f"Error al eliminar usuario: {e}")
            return False

    @staticmethod
    def validar_login(correo, contraseña):
        """
        Valida las credenciales de login de un usuario

        Args:
            correo: Correo electrónico
            contraseña: Contraseña en texto plano

        Returns:
            Objeto Usuario si las credenciales son válidas, None en caso contrario
        """
        try:
            usuario = Usuario.obtener_por_correo(correo)

            if usuario and Usuario._verificar_contraseña(contraseña, usuario.contraseña):
                return usuario
            return None

        except Exception as e:
            print(f"Error al validar login: {e}")
            return None

    @staticmethod
    def _hashear_contraseña(contraseña):
        """
        Hashea una contraseña usando bcrypt

        Args:
            contraseña: Contraseña en texto plano

        Returns:
            Contraseña hasheada
        """
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(contraseña.encode('utf-8'), salt).decode('utf-8')

    @staticmethod
    def _verificar_contraseña(contraseña, contraseña_hash):
        """
        Verifica si una contraseña coincide con su hash

        Args:
            contraseña: Contraseña en texto plano
            contraseña_hash: Hash almacenado en la BD

        Returns:
            True si coincide, False en caso contrario
        """
        return bcrypt.checkpw(
            contraseña.encode('utf-8'),
            contraseña_hash.encode('utf-8')
        )

    def __repr__(self):
        return f"Usuario(id={self.id}, nombre='{self.nombre}', correo='{self.correo}', rol='{self.rol}')"
