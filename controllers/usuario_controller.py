"""
Controlador de Usuario
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import re
from models.usuario import Usuario


class UsuarioController:
    """Controlador para gestionar la lógica de negocio de usuarios"""

    # Sesión actual del usuario autenticado
    _usuario_actual = None

    @classmethod
    def login(cls, correo, contraseña):
        """
        Autentica un usuario en el sistema

        Args:
            correo: Correo electrónico del usuario
            contraseña: Contraseña del usuario

        Returns:
            tuple: (éxito: bool, mensaje: str, usuario: Usuario o None)
        """
        # Validar campos vacíos
        if not correo or not contraseña:
            return False, "Por favor ingrese correo y contraseña", None

        # Validar formato de correo
        if not cls._validar_correo(correo):
            return False, "Formato de correo electrónico inválido", None

        # Validar credenciales
        usuario = Usuario.validar_login(correo, contraseña)

        if usuario:
            cls._usuario_actual = usuario
            return True, f"Bienvenido {usuario.nombre}", usuario
        else:
            return False, "Correo o contraseña incorrectos", None

    @classmethod
    def logout(cls):
        """Cierra la sesión del usuario actual"""
        cls._usuario_actual = None

    @classmethod
    def obtener_usuario_actual(cls):
        """
        Obtiene el usuario actualmente autenticado

        Returns:
            Usuario actual o None si no hay sesión
        """
        return cls._usuario_actual

    @classmethod
    def es_administrador(cls):
        """
        Verifica si el usuario actual es administrador

        Returns:
            True si es administrador, False en caso contrario
        """
        if cls._usuario_actual:
            return cls._usuario_actual.rol == 'Administrador'
        return False

    @classmethod
    def crear_usuario(cls, nombre, correo, contraseña, confirmar_contraseña, rol):
        """
        Crea un nuevo usuario con validaciones

        Args:
            nombre: Nombre del usuario
            correo: Correo electrónico
            contraseña: Contraseña
            confirmar_contraseña: Confirmación de contraseña
            rol: Rol del usuario (Administrador/Vendedor)

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        # Validar que el usuario actual sea administrador
        if not cls.es_administrador():
            return False, "No tiene permisos para crear usuarios"

        # Validar campos vacíos
        if not all([nombre, correo, contraseña, confirmar_contraseña, rol]):
            return False, "Todos los campos son obligatorios"

        # Validar formato de correo
        if not cls._validar_correo(correo):
            return False, "Formato de correo electrónico inválido"

        # Validar que las contraseñas coincidan
        if contraseña != confirmar_contraseña:
            return False, "Las contraseñas no coinciden"

        # Validar longitud de contraseña
        if len(contraseña) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres"

        # Validar rol
        if rol not in ['Administrador', 'Vendedor']:
            return False, "Rol inválido"

        # Verificar si el correo ya existe
        if Usuario.obtener_por_correo(correo):
            return False, "El correo electrónico ya está registrado"

        # Crear usuario
        id_usuario = Usuario.crear(nombre, correo, contraseña, rol)

        if id_usuario:
            return True, "Usuario creado exitosamente"
        else:
            return False, "Error al crear el usuario"

    @classmethod
    def obtener_todos_usuarios(cls):
        """
        Obtiene todos los usuarios del sistema

        Returns:
            tuple: (éxito: bool, mensaje: str, usuarios: list)
        """
        if not cls.es_administrador():
            return False, "No tiene permisos para ver usuarios", []

        usuarios = Usuario.obtener_todos()
        return True, "", usuarios

    @classmethod
    def actualizar_usuario(cls, id_usuario, nombre=None, correo=None,
                          contraseña=None, confirmar_contraseña=None, rol=None):
        """
        Actualiza un usuario existente

        Args:
            id_usuario: ID del usuario a actualizar
            nombre: Nuevo nombre (opcional)
            correo: Nuevo correo (opcional)
            contraseña: Nueva contraseña (opcional)
            confirmar_contraseña: Confirmación de nueva contraseña (opcional)
            rol: Nuevo rol (opcional)

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        if not cls.es_administrador():
            return False, "No tiene permisos para actualizar usuarios"

        # Si se proporciona correo, validar formato
        if correo and not cls._validar_correo(correo):
            return False, "Formato de correo electrónico inválido"

        # Si se proporciona contraseña, validar
        if contraseña:
            if not confirmar_contraseña:
                return False, "Debe confirmar la nueva contraseña"
            if contraseña != confirmar_contraseña:
                return False, "Las contraseñas no coinciden"
            if len(contraseña) < 6:
                return False, "La contraseña debe tener al menos 6 caracteres"

        # Validar rol si se proporciona
        if rol and rol not in ['Administrador', 'Vendedor']:
            return False, "Rol inválido"

        # Actualizar usuario
        exito = Usuario.actualizar(id_usuario, nombre, correo, contraseña, rol)

        if exito:
            return True, "Usuario actualizado exitosamente"
        else:
            return False, "Error al actualizar el usuario"

    @classmethod
    def eliminar_usuario(cls, id_usuario):
        """
        Elimina un usuario del sistema

        Args:
            id_usuario: ID del usuario a eliminar

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        if not cls.es_administrador():
            return False, "No tiene permisos para eliminar usuarios"

        # Evitar que el usuario se elimine a sí mismo
        if cls._usuario_actual and cls._usuario_actual.id == id_usuario:
            return False, "No puede eliminar su propio usuario"

        # Eliminar usuario
        exito = Usuario.eliminar(id_usuario)

        if exito:
            return True, "Usuario eliminado exitosamente"
        else:
            return False, "Error al eliminar el usuario"

    @staticmethod
    def _validar_correo(correo):
        """
        Valida el formato de un correo electrónico

        Args:
            correo: Correo a validar

        Returns:
            True si el formato es válido, False en caso contrario
        """
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron, correo) is not None
