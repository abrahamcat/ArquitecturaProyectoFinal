"""
Controlador de Ruta
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.ruta import Ruta
from controllers.usuario_controller import UsuarioController
from utils.validaciones import Validaciones


class RutaController:
    """Controlador para gestionar la lógica de negocio de rutas"""

    @classmethod
    def crear_ruta(cls, descripcion, origen, destino, tipo_bus, precio_base, duracion_estimada_horas):
        """Crea una nueva ruta con validaciones"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para gestionar rutas", None

        # Validar campos obligatorios
        if not all([descripcion, origen, destino, tipo_bus, precio_base, duracion_estimada_horas]):
            return False, "Todos los campos son obligatorios", None

        # Validar tipo de bus
        if tipo_bus not in Ruta.TIPOS_BUS:
            return False, f"Tipo de bus debe ser: {', '.join(Ruta.TIPOS_BUS)}", None

        # Validar precio
        es_valido, mensaje, precio = Validaciones.validar_precio(precio_base)
        if not es_valido:
            return False, mensaje, None

        # Validar duración
        try:
            duracion = float(duracion_estimada_horas)
            if duracion <= 0 or duracion > 24:
                return False, "La duración debe estar entre 0 y 24 horas", None
        except (ValueError, TypeError):
            return False, "La duración debe ser un número válido", None

        # Crear ruta
        id_ruta = Ruta.crear(descripcion, origen, destino, tipo_bus, precio, duracion, 'Activa')

        if id_ruta:
            return True, "Ruta creada exitosamente", id_ruta
        else:
            return False, "Error al crear la ruta", None

    @classmethod
    def actualizar_ruta(cls, id_ruta, descripcion=None, origen=None, destino=None,
                       tipo_bus=None, precio_base=None, duracion_estimada_horas=None, estado=None):
        """Actualiza una ruta existente"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para actualizar rutas"

        # Validar tipo de bus si se proporciona
        if tipo_bus and tipo_bus not in Ruta.TIPOS_BUS:
            return False, f"Tipo de bus debe ser: {', '.join(Ruta.TIPOS_BUS)}"

        # Validar precio si se proporciona
        if precio_base is not None:
            es_valido, mensaje, precio_base = Validaciones.validar_precio(precio_base)
            if not es_valido:
                return False, mensaje

        # Validar duración si se proporciona
        if duracion_estimada_horas is not None:
            try:
                duracion_estimada_horas = float(duracion_estimada_horas)
                if duracion_estimada_horas <= 0 or duracion_estimada_horas > 24:
                    return False, "La duración debe estar entre 0 y 24 horas"
            except (ValueError, TypeError):
                return False, "La duración debe ser un número válido"

        # Validar estado si se proporciona
        if estado and estado not in Ruta.ESTADOS:
            return False, f"Estado debe ser: {', '.join(Ruta.ESTADOS)}"

        # Actualizar ruta
        exito = Ruta.actualizar(id_ruta, descripcion, origen, destino, tipo_bus,
                               precio_base, duracion_estimada_horas, estado)

        if exito:
            return True, "Ruta actualizada exitosamente"
        else:
            return False, "Error al actualizar la ruta"

    @classmethod
    def eliminar_ruta(cls, id_ruta):
        """Elimina una ruta del sistema"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para eliminar rutas"

        # Eliminar ruta
        exito = Ruta.eliminar(id_ruta)

        if exito:
            return True, "Ruta eliminada exitosamente"
        else:
            return False, "Error al eliminar la ruta"

    @classmethod
    def obtener_todas_rutas(cls):
        """Obtiene todas las rutas"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        rutas = Ruta.obtener_todas()
        return True, "", rutas

    @classmethod
    def obtener_rutas_activas(cls):
        """Obtiene solo las rutas activas"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", []

        rutas = Ruta.obtener_activas()
        return True, "", rutas
