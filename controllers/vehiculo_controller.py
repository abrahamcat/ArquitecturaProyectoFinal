"""
Controlador de Vehículo
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.vehiculo import Vehiculo
from controllers.usuario_controller import UsuarioController
from utils.validaciones import Validaciones


class VehiculoController:
    """Controlador para gestionar la lógica de negocio de vehículos"""

    @classmethod
    def crear_vehiculo(cls, placa, capacidad, tipo, estado, marca, modelo, año):
        """Crea un nuevo vehículo con validaciones"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para gestionar vehículos", None

        # Validar campos obligatorios
        if not all([placa, capacidad, tipo, estado, marca, modelo, año]):
            return False, "Todos los campos son obligatorios", None

        # Validar placa
        es_valido, mensaje = Validaciones.validar_placa_boliviana(placa)
        if not es_valido:
            return False, mensaje, None
        placa = Validaciones.formatear_placa(placa)

        # Validar capacidad
        es_valido, mensaje, capacidad_int = Validaciones.validar_capacidad(capacidad)
        if not es_valido:
            return False, mensaje, None

        # Validar tipo
        if tipo not in Vehiculo.TIPOS:
            return False, f"Tipo debe ser uno de: {', '.join(Vehiculo.TIPOS)}", None

        # Validar estado
        if estado not in Vehiculo.ESTADOS:
            return False, f"Estado debe ser uno de: {', '.join(Vehiculo.ESTADOS)}", None

        # Validar año
        try:
            año_int = int(año)
            if año_int < 2000 or año_int > 2030:
                return False, "El año debe estar entre 2000 y 2030", None
        except (ValueError, TypeError):
            return False, "El año debe ser un número válido", None

        # Verificar si la placa ya existe
        if Vehiculo.obtener_por_placa(placa):
            return False, "Ya existe un vehículo con esta placa", None

        # Crear vehículo
        id_vehiculo = Vehiculo.crear(placa, capacidad_int, tipo, estado, marca, modelo, año_int)

        if id_vehiculo:
            return True, "Vehículo registrado exitosamente", id_vehiculo
        else:
            return False, "Error al registrar el vehículo", None

    @classmethod
    def actualizar_vehiculo(cls, id_vehiculo, placa=None, capacidad=None, tipo=None,
                           estado=None, marca=None, modelo=None, año=None):
        """Actualiza un vehículo existente"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para actualizar vehículos"

        # Validar placa si se proporciona
        if placa:
            es_valido, mensaje = Validaciones.validar_placa_boliviana(placa)
            if not es_valido:
                return False, mensaje
            placa = Validaciones.formatear_placa(placa)

        # Validar capacidad si se proporciona
        if capacidad is not None:
            es_valido, mensaje, capacidad = Validaciones.validar_capacidad(capacidad)
            if not es_valido:
                return False, mensaje

        # Validar tipo si se proporciona
        if tipo and tipo not in Vehiculo.TIPOS:
            return False, f"Tipo debe ser uno de: {', '.join(Vehiculo.TIPOS)}"

        # Validar estado si se proporciona
        if estado and estado not in Vehiculo.ESTADOS:
            return False, f"Estado debe ser uno de: {', '.join(Vehiculo.ESTADOS)}"

        # Validar año si se proporciona
        if año is not None:
            try:
                año = int(año)
                if año < 2000 or año > 2030:
                    return False, "El año debe estar entre 2000 y 2030"
            except (ValueError, TypeError):
                return False, "El año debe ser un número válido"

        # Actualizar vehículo
        exito = Vehiculo.actualizar(id_vehiculo, placa, capacidad, tipo, estado, marca, modelo, año)

        if exito:
            return True, "Vehículo actualizado exitosamente"
        else:
            return False, "Error al actualizar el vehículo"

    @classmethod
    def eliminar_vehiculo(cls, id_vehiculo):
        """Elimina un vehículo del sistema"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para eliminar vehículos"

        # Verificar si tiene asientos configurados
        from models.asiento import Asiento
        asientos = Asiento.obtener_por_vehiculo(id_vehiculo)
        if asientos:
            return False, "No se puede eliminar un vehículo con asientos configurados"

        # Eliminar vehículo
        exito = Vehiculo.eliminar(id_vehiculo)

        if exito:
            return True, "Vehículo eliminado exitosamente"
        else:
            return False, "Error al eliminar el vehículo"

    @classmethod
    def buscar_vehiculos(cls, criterio):
        """Busca vehículos"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para consultar vehículos", []

        if not criterio or len(criterio.strip()) < 2:
            return False, "Ingrese al menos 2 caracteres para buscar", []

        vehiculos = Vehiculo.buscar(criterio)
        return True, "", vehiculos

    @classmethod
    def obtener_todos_vehiculos(cls):
        """Obtiene todos los vehículos"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para consultar vehículos", []

        vehiculos = Vehiculo.obtener_todos()
        return True, "", vehiculos

    @classmethod
    def obtener_por_estado(cls, estado):
        """Obtiene vehículos por estado"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos", []

        vehiculos = Vehiculo.obtener_por_estado(estado)
        return True, "", vehiculos

    @classmethod
    def obtener_por_tipo(cls, tipo):
        """Obtiene vehículos por tipo"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos", []

        vehiculos = Vehiculo.obtener_por_tipo(tipo)
        return True, "", vehiculos
