"""
Controlador de Cliente
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.cliente import Cliente
from controllers.usuario_controller import UsuarioController
from utils.validaciones import Validaciones


class ClienteController:
    """Controlador para gestionar la lógica de negocio de clientes"""

    @classmethod
    def crear_cliente(cls, nombres, apellidos, tipo_documento, numero_documento, telefono=None):
        """
        Crea un nuevo cliente con validaciones

        Args:
            nombres: Nombres del cliente
            apellidos: Apellidos del cliente
            tipo_documento: 'CI' o 'NIT'
            numero_documento: Número de documento
            telefono: Teléfono del cliente (opcional)

        Returns:
            tuple: (éxito: bool, mensaje: str, id_cliente: int o None)
        """
        # Validar que el usuario tenga permisos
        usuario_actual = UsuarioController.obtener_usuario_actual()
        if not usuario_actual:
            return False, "No hay sesión activa", None

        # Los vendedores solo pueden registrar, no editar ni eliminar
        # Los administradores tienen todos los permisos

        # Validar campos obligatorios
        if not all([nombres, apellidos, tipo_documento, numero_documento]):
            return False, "Todos los campos son obligatorios excepto teléfono", None

        # Validar nombres y apellidos (solo letras y espacios)
        if not cls._validar_nombre(nombres):
            return False, "Los nombres solo pueden contener letras y espacios", None

        if not cls._validar_nombre(apellidos):
            return False, "Los apellidos solo pueden contener letras y espacios", None

        # Validar tipo de documento
        if tipo_documento not in ['CI', 'NIT']:
            return False, "El tipo de documento debe ser CI o NIT", None

        # Validar documento según tipo
        if tipo_documento == 'CI':
            es_valido, mensaje = Validaciones.validar_ci_boliviano(numero_documento)
            if not es_valido:
                return False, mensaje, None
        else:  # NIT
            es_valido, mensaje = Validaciones.validar_nit(numero_documento)
            if not es_valido:
                return False, mensaje, None

        # Validar teléfono si se proporciona
        if telefono:
            es_valido, mensaje = Validaciones.validar_telefono_boliviano(telefono)
            if not es_valido:
                return False, mensaje, None
            # Formatear teléfono
            telefono = Validaciones.formatear_telefono(telefono)

        # Verificar si el documento ya existe
        cliente_existente = Cliente.obtener_por_documento(numero_documento)
        if cliente_existente:
            return False, "Ya existe un cliente con este número de documento", None

        # Crear cliente
        id_cliente = Cliente.crear(nombres, apellidos, tipo_documento, numero_documento, telefono)

        if id_cliente:
            return True, "Cliente registrado exitosamente", id_cliente
        else:
            return False, "Error al registrar el cliente", None

    @classmethod
    def actualizar_cliente(cls, id_cliente, nombres=None, apellidos=None,
                          tipo_documento=None, numero_documento=None, telefono=None):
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
            tuple: (éxito: bool, mensaje: str)
        """
        # Solo administradores pueden actualizar
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para actualizar clientes"

        # Validar nombres si se proporciona
        if nombres and not cls._validar_nombre(nombres):
            return False, "Los nombres solo pueden contener letras y espacios"

        # Validar apellidos si se proporciona
        if apellidos and not cls._validar_nombre(apellidos):
            return False, "Los apellidos solo pueden contener letras y espacios"

        # Validar tipo de documento si se proporciona
        if tipo_documento and tipo_documento not in ['CI', 'NIT']:
            return False, "El tipo de documento debe ser CI o NIT"

        # Validar documento según tipo si se proporciona
        if numero_documento:
            # Obtener tipo de documento actual o usar el nuevo
            if not tipo_documento:
                cliente_actual = Cliente.obtener_por_id(id_cliente)
                if cliente_actual:
                    tipo_documento = cliente_actual.tipo_documento

            if tipo_documento == 'CI':
                es_valido, mensaje = Validaciones.validar_ci_boliviano(numero_documento)
                if not es_valido:
                    return False, mensaje
            else:
                es_valido, mensaje = Validaciones.validar_nit(numero_documento)
                if not es_valido:
                    return False, mensaje

        # Validar teléfono si se proporciona
        if telefono:
            es_valido, mensaje = Validaciones.validar_telefono_boliviano(telefono)
            if not es_valido:
                return False, mensaje
            telefono = Validaciones.formatear_telefono(telefono)

        # Actualizar cliente
        exito = Cliente.actualizar(id_cliente, nombres, apellidos, tipo_documento,
                                   numero_documento, telefono)

        if exito:
            return True, "Cliente actualizado exitosamente"
        else:
            return False, "Error al actualizar el cliente"

    @classmethod
    def eliminar_cliente(cls, id_cliente):
        """
        Elimina un cliente del sistema

        Args:
            id_cliente: ID del cliente a eliminar

        Returns:
            tuple: (éxito: bool, mensaje: str)
        """
        # Solo administradores pueden eliminar
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para eliminar clientes"

        # Verificar si el cliente tiene ventas asociadas
        estadisticas = Cliente.obtener_estadisticas(id_cliente)
        if estadisticas['total_viajes'] > 0:
            return False, "No se puede eliminar un cliente con ventas registradas"

        # Eliminar cliente
        exito = Cliente.eliminar(id_cliente)

        if exito:
            return True, "Cliente eliminado exitosamente"
        else:
            return False, "Error al eliminar el cliente"

    @classmethod
    def buscar_clientes(cls, criterio):
        """
        Busca clientes por nombre, documento o teléfono

        Args:
            criterio: Texto a buscar

        Returns:
            tuple: (éxito: bool, mensaje: str, clientes: list)
        """
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        if not criterio or len(criterio.strip()) < 2:
            return False, "Ingrese al menos 2 caracteres para buscar", []

        clientes = Cliente.buscar(criterio)
        return True, "", clientes

    @classmethod
    def obtener_todos_clientes(cls, limite=None):
        """
        Obtiene todos los clientes

        Args:
            limite: Número máximo de registros (opcional)

        Returns:
            tuple: (éxito: bool, mensaje: str, clientes: list)
        """
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        clientes = Cliente.obtener_todos(limite)
        return True, "", clientes

    @classmethod
    def obtener_cliente_por_documento(cls, numero_documento):
        """
        Obtiene un cliente por su número de documento

        Args:
            numero_documento: Número de documento

        Returns:
            tuple: (éxito: bool, mensaje: str, cliente: Cliente o None)
        """
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", None

        cliente = Cliente.obtener_por_documento(numero_documento)
        if cliente:
            return True, "", cliente
        else:
            return False, "Cliente no encontrado", None

    @classmethod
    def obtener_estadisticas_cliente(cls, id_cliente):
        """
        Obtiene estadísticas de un cliente

        Args:
            id_cliente: ID del cliente

        Returns:
            tuple: (éxito: bool, mensaje: str, estadisticas: dict)
        """
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", {}

        estadisticas = Cliente.obtener_estadisticas(id_cliente)
        return True, "", estadisticas

    @staticmethod
    def _validar_nombre(nombre):
        """
        Valida que un nombre contenga solo letras, espacios y acentos

        Args:
            nombre: Nombre a validar

        Returns:
            True si es válido, False en caso contrario
        """
        import re
        # Permitir letras (con acentos), espacios y apóstrofes
        patron = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s']+$"
        return bool(re.match(patron, nombre))
