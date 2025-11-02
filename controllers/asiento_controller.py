"""
Controlador de Asiento
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.asiento import Asiento
from models.vehiculo import Vehiculo
from controllers.usuario_controller import UsuarioController


class AsientoController:
    """Controlador para gestionar la lógica de negocio de asientos"""

    @classmethod
    def obtener_asientos_vehiculo(cls, id_vehiculo):
        """Obtiene todos los asientos de un vehículo"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos", []

        asientos = Asiento.obtener_por_vehiculo(id_vehiculo)
        return True, "", asientos

    @classmethod
    def generar_asientos_automatico(cls, id_vehiculo):
        """Genera asientos automáticamente para un vehículo"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para configurar asientos"

        # Verificar que el vehículo existe
        vehiculo = Vehiculo.obtener_por_id(id_vehiculo)
        if not vehiculo:
            return False, "Vehículo no encontrado"

        # Generar asientos
        exito = Asiento.generar_automatico(id_vehiculo, vehiculo.capacidad)

        if exito:
            return True, f"Se generaron {vehiculo.capacidad} asientos exitosamente"
        else:
            return False, "Error al generar asientos"

    @classmethod
    def eliminar_asientos_vehiculo(cls, id_vehiculo):
        """Elimina todos los asientos de un vehículo"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para configurar asientos"

        exito = Asiento.eliminar_por_vehiculo(id_vehiculo)

        if exito:
            return True, "Asientos eliminados exitosamente"
        else:
            return False, "Error al eliminar asientos"

    @classmethod
    def crear_asiento(cls, id_vehiculo, nro_asiento, tipo, piso, fila, columna):
        """Crea un asiento individual"""
        if not UsuarioController.es_administrador():
            return False, "No tiene permisos para configurar asientos", None

        # Validar tipo
        if tipo not in Asiento.TIPOS:
            return False, f"Tipo debe ser: {', '.join(Asiento.TIPOS)}", None

        # Validar piso
        if piso not in [1, 2]:
            return False, "El piso debe ser 1 o 2", None

        # Crear asiento
        id_asiento = Asiento.crear(id_vehiculo, nro_asiento, tipo, piso, fila, columna)

        if id_asiento:
            return True, "Asiento creado exitosamente", id_asiento
        else:
            return False, "Error al crear asiento (puede estar duplicado)", None
