"""
Controlador de Chofer
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.chofer import Chofer
from controllers.usuario_controller import UsuarioController
from utils.validaciones import Validaciones


class ChoferController:
    """Controlador para gestionar la lógica de negocio de choferes"""

    @classmethod
    def crear_chofer(cls, nombre, ci, telefono, licencia_conducir):
        """
        Crea un nuevo chofer con validaciones

        Args:
            nombre: Nombre del chofer
            ci: Cédula de Identidad
            telefono: Teléfono
            licencia_conducir: Número de licencia

        Returns:
            tuple: (éxito: bool, mensaje: str, id_chofer: int o None)
        """
        # Solo administradores pueden gestionar choferes
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para gestionar choferes", None

        # Validar campos obligatorios
        if not all([nombre, ci, licencia_conducir]):
            return False, "Nombre, CI y licencia son obligatorios", None

        # Validar nombre
        if not cls._validar_nombre(nombre):
            return False, "El nombre solo puede contener letras y espacios", None

        # Validar CI
        es_valido, mensaje = Validaciones.validar_ci_boliviano(ci)
        if not es_valido:
            return False, mensaje, None

        # Validar teléfono
        if telefono:
            es_valido, mensaje = Validaciones.validar_telefono_boliviano(telefono)
            if not es_valido:
                return False, mensaje, None
            telefono = Validaciones.formatear_telefono(telefono)

        # Validar licencia
        if not licencia_conducir or len(licencia_conducir.strip()) < 5:
            return False, "La licencia de conducir debe tener al menos 5 caracteres", None

        # Verificar si el CI ya existe
        chofer_existente = Chofer.obtener_por_ci(ci)
        if chofer_existente:
            return False, "Ya existe un chofer con este CI", None

        # Crear chofer
        id_chofer = Chofer.crear(nombre, ci, telefono, licencia_conducir)

        if id_chofer:
            return True, "Chofer registrado exitosamente", id_chofer
        else:
            return False, "Error al registrar el chofer", None

    @classmethod
    def actualizar_chofer(cls, id_chofer, nombre=None, ci=None, telefono=None, licencia_conducir=None):
        """
        Actualiza un chofer existente

        Args:
            id_chofer: ID del chofer
            nombre: Nuevo nombre (opcional)
            ci: Nuevo CI (opcional)
            telefono: Nuevo teléfono (opcional)
            licencia_conducir: Nueva licencia (opcional)

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para actualizar choferes"

        # Validar nombre si se proporciona
        if nombre and not cls._validar_nombre(nombre):
            return False, "El nombre solo puede contener letras y espacios"

        # Validar CI si se proporciona
        if ci:
            es_valido, mensaje = Validaciones.validar_ci_boliviano(ci)
            if not es_valido:
                return False, mensaje

        # Validar teléfono si se proporciona
        if telefono:
            es_valido, mensaje = Validaciones.validar_telefono_boliviano(telefono)
            if not es_valido:
                return False, mensaje
            telefono = Validaciones.formatear_telefono(telefono)

        # Validar licencia si se proporciona
        if licencia_conducir and len(licencia_conducir.strip()) < 5:
            return False, "La licencia debe tener al menos 5 caracteres"

        # Actualizar chofer
        exito = Chofer.actualizar(id_chofer, nombre, ci, telefono, licencia_conducir)

        if exito:
            return True, "Chofer actualizado exitosamente"
        else:
            return False, "Error al actualizar el chofer"

    @classmethod
    def eliminar_chofer(cls, id_chofer):
        """
        Elimina un chofer del sistema

        Args:
            id_chofer: ID del chofer

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para eliminar choferes"

        # Verificar si tiene viajes asignados
        historial = Chofer.obtener_historial_viajes(id_chofer)
        if historial:
            return False, "No se puede eliminar un chofer con viajes asignados"

        # Eliminar chofer
        exito = Chofer.eliminar(id_chofer)

        if exito:
            return True, "Chofer eliminado exitosamente"
        else:
            return False, "Error al eliminar el chofer"

    @classmethod
    def buscar_choferes(cls, criterio):
        """
        Busca choferes

        Args:
            criterio: Texto a buscar

        Returns:
            tuple: (éxito: bool, mensaje: str, choferes: list)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para consultar choferes", []

        if not criterio or len(criterio.strip()) < 2:
            return False, "Ingrese al menos 2 caracteres para buscar", []

        choferes = Chofer.buscar(criterio)
        return True, "", choferes

    @classmethod
    def obtener_todos_choferes(cls):
        """
        Obtiene todos los choferes

        Returns:
            tuple: (éxito: bool, mensaje: str, choferes: list)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para consultar choferes", []

        choferes = Chofer.obtener_todos()
        return True, "", choferes

    @classmethod
    def obtener_historial_viajes(cls, id_chofer):
        """
        Obtiene el historial de viajes de un chofer

        Args:
            id_chofer: ID del chofer

        Returns:
            tuple: (éxito: bool, mensaje: str, viajes: list)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para ver el historial", []

        viajes = Chofer.obtener_historial_viajes(id_chofer)
        return True, "", viajes

    @staticmethod
    def _validar_nombre(nombre):
        """
        Valida que un nombre contenga solo letras y espacios

        Args:
            nombre: Nombre a validar

        Returns:
            True si es válido, False en caso contrario
        """
        import re
        patron = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s']+$"
        return bool(re.match(patron, nombre))
