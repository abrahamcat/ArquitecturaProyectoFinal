"""
Controlador de Viaje
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.viaje import Viaje
from models.viaje_chofer import ViajeChofer
from models.vehiculo import Vehiculo
from models.chofer import Chofer
from controllers.usuario_controller import UsuarioController
from utils.validaciones import Validaciones
from datetime import datetime, date


class ViajeController:
    """Controlador para gestionar la lógica de negocio de viajes"""

    @classmethod
    def crear_viaje(cls, id_ruta, id_vehiculo, fecha_salida, hora_salida,
                    precio, choferes_ids):
        """
        Crea un nuevo viaje con validaciones

        Args:
            choferes_ids: Lista de tuplas (id_chofer, rol)
        """
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para programar viajes", None

        # Validar campos obligatorios
        if not all([id_ruta, id_vehiculo, fecha_salida, hora_salida, precio]):
            return False, "Todos los campos son obligatorios", None

        # Validar precio
        es_valido, mensaje, precio_float = Validaciones.validar_precio(precio)
        if not es_valido:
            return False, mensaje, None

        # Validar fecha (no puede ser del pasado)
        try:
            if isinstance(fecha_salida, str):
                fecha = datetime.strptime(fecha_salida, '%Y-%m-%d').date()
            else:
                fecha = fecha_salida

            if fecha < date.today():
                return False, "La fecha no puede ser del pasado", None
        except ValueError:
            return False, "Formato de fecha inválido", None

        # Verificar disponibilidad del vehículo
        if not Vehiculo.verificar_disponibilidad(id_vehiculo, fecha):
            return False, "El vehículo no está disponible en esta fecha", None

        # Verificar que haya al menos un chofer principal
        if not choferes_ids:
            return False, "Debe asignar al menos un chofer principal", None

        tiene_principal = any(rol == 'Principal' for _, rol in choferes_ids)
        if not tiene_principal:
            return False, "Debe haber al menos un chofer principal", None

        # Verificar disponibilidad de choferes
        for id_chofer, _ in choferes_ids:
            if not Chofer.verificar_disponibilidad(id_chofer, fecha, hora_salida):
                chofer = Chofer.obtener_por_id(id_chofer)
                nombre = chofer.nombre if chofer else f"ID {id_chofer}"
                return False, f"El chofer {nombre} no está disponible", None

        # Crear viaje
        id_viaje = Viaje.crear(id_ruta, id_vehiculo, fecha, hora_salida, precio_float)

        if not id_viaje:
            return False, "Error al crear el viaje", None

        # Asignar choferes
        for id_chofer, rol in choferes_ids:
            ViajeChofer.asignar_chofer(id_viaje, id_chofer, rol)

        return True, "Viaje programado exitosamente", id_viaje

    @classmethod
    def obtener_todos_viajes(cls):
        """Obtiene todos los viajes"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        viajes = Viaje.obtener_con_detalles()
        return True, "", viajes

    @classmethod
    def obtener_proximos_viajes(cls):
        """Obtiene los próximos viajes disponibles"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        viajes = Viaje.obtener_con_detalles()
        # Filtrar solo los próximos
        proximos = [v for v in viajes if v['estado'] in ['Programado', 'En Curso']]
        return True, "", proximos

    @classmethod
    def obtener_asientos_disponibles(cls, id_viaje):
        """Obtiene los asientos disponibles de un viaje"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        asientos = Viaje.obtener_asientos_disponibles(id_viaje)
        return True, "", asientos

    @classmethod
    def cancelar_viaje(cls, id_viaje):
        """Cancela un viaje"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para cancelar viajes"

        # Verificar si tiene ventas
        # (Por ahora solo cancelamos)
        exito = Viaje.cancelar(id_viaje)

        if exito:
            return True, "Viaje cancelado exitosamente"
        else:
            return False, "Error al cancelar el viaje"

    @classmethod
    def obtener_choferes_viaje(cls, id_viaje):
        """Obtiene los choferes asignados a un viaje"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        choferes = ViajeChofer.obtener_choferes_viaje(id_viaje)
        return True, "", choferes
