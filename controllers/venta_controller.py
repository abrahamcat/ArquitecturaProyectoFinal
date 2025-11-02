"""
Controlador de Venta
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from models.venta import Venta
from models.viaje import Viaje
from controllers.usuario_controller import UsuarioController


class VentaController:
    """Controlador para gestionar la lógica de negocio de ventas"""

    @classmethod
    def realizar_venta(cls, id_viaje, id_cliente, id_asiento, precio_venta, metodo_pago, observaciones=None):
        """Realiza una venta de pasaje"""
        usuario_actual = UsuarioController.obtener_usuario_actual()
        if not usuario_actual:
            return False, "No hay sesión activa", None

        # Validar campos obligatorios
        if not all([id_viaje, id_cliente, id_asiento, precio_venta, metodo_pago]):
            return False, "Todos los campos son obligatorios", None

        # Validar método de pago
        if metodo_pago not in Venta.METODOS_PAGO:
            return False, f"Método de pago inválido. Debe ser: {', '.join(Venta.METODOS_PAGO)}", None

        # Verificar que el viaje existe y está programado
        viaje = Viaje.obtener_por_id(id_viaje)
        if not viaje:
            return False, "El viaje no existe", None

        if viaje.estado not in ['Programado', 'En Curso']:
            return False, "El viaje no está disponible para venta", None

        # Verificar que el asiento está disponible
        asientos = Viaje.obtener_asientos_disponibles(id_viaje)
        asiento_disponible = next((a for a in asientos if a['id'] == id_asiento), None)

        if not asiento_disponible:
            return False, "El asiento no pertenece a este viaje", None

        if asiento_disponible['estado'] != 'Disponible':
            return False, "El asiento ya está ocupado", None

        # Validar precio
        try:
            precio = float(precio_venta)
            if precio <= 0:
                return False, "El precio debe ser mayor a cero", None
        except ValueError:
            return False, "El precio debe ser un número válido", None

        # Crear venta
        id_venta = Venta.crear(
            id_viaje,
            id_cliente,
            id_asiento,
            precio,
            usuario_actual.id,
            metodo_pago,
            observaciones
        )

        if id_venta:
            return True, "Venta realizada exitosamente", id_venta
        else:
            return False, "Error al realizar la venta", None

    @classmethod
    def cancelar_venta(cls, numero_boleto):
        """Cancela una venta de pasaje"""
        usuario_actual = UsuarioController.obtener_usuario_actual()
        if not usuario_actual:
            return False, "No hay sesión activa"

        # Obtener venta
        venta = Venta.obtener_por_boleto(numero_boleto)
        if not venta:
            return False, "Venta no encontrada"

        if venta.estado == 'Cancelado':
            return False, "La venta ya está cancelada"

        # Verificar permisos
        es_admin = UsuarioController.es_administrador()
        es_vendedor_original = venta.id_vendedor == usuario_actual.id

        if not (es_admin or es_vendedor_original):
            return False, "No tiene permisos para cancelar esta venta"

        # Cancelar venta
        exito = Venta.cancelar(venta.id, usuario_actual.id)

        if exito:
            return True, "Venta cancelada exitosamente"
        else:
            return False, "Error al cancelar la venta"

    @classmethod
    def obtener_venta_completa(cls, id_venta):
        """Obtiene información completa de una venta para el comprobante"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", None

        detalles = Venta.obtener_con_detalles(id_venta)
        if detalles:
            return True, "", detalles
        else:
            return False, "Venta no encontrada", None

    @classmethod
    def obtener_mis_ventas(cls):
        """Obtiene las ventas del vendedor actual"""
        usuario_actual = UsuarioController.obtener_usuario_actual()
        if not usuario_actual:
            return False, "No hay sesión activa", []

        ventas = Venta.obtener_por_vendedor(usuario_actual.id)
        return True, "", ventas

    @classmethod
    def buscar_venta_por_boleto(cls, numero_boleto):
        """Busca una venta por número de boleto"""
        if not UsuarioController.obtener_usuario_actual():
            return False, "No hay sesión activa", None

        venta = Venta.obtener_por_boleto(numero_boleto)
        if venta:
            detalles = Venta.obtener_con_detalles(venta.id)
            return True, "", detalles
        else:
            return False, "Venta no encontrada", None
