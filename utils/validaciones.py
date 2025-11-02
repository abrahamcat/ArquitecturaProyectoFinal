"""
Utilidades de Validación
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import re


class Validaciones:
    """Clase con métodos estáticos para validaciones comunes"""

    # Códigos de departamento para CI boliviano
    CODIGOS_DEPARTAMENTO = {
        '1': 'Chuquisaca',
        '2': 'La Paz',
        '3': 'Cochabamba',
        '4': 'Oruro',
        '5': 'Potosí',
        '6': 'Tarija',
        '7': 'Santa Cruz',
        '8': 'Beni',
        '9': 'Pando'
    }

    @staticmethod
    def validar_ci_boliviano(ci):
        """
        Valida formato de Cédula de Identidad boliviana

        Formato: 1234567 o 1234567-1L (7-8 dígitos + código departamento)

        Args:
            ci: Cédula de Identidad a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str)
        """
        if not ci:
            return False, "El CI no puede estar vacía"

        # Eliminar espacios
        ci = ci.strip()

        # Patrón: 7-8 dígitos opcionalmente seguidos de guión y código departamento
        patron = r'^(\d{7,8})(-?([A-Z]{2}))?$'
        match = re.match(patron, ci.upper())

        if not match:
            return False, "Formato de CI inválido. Ej: 1234567 o 1234567-OR"

        numero = match.group(1)
        codigo = match.group(3)

        return True, "CI válida"

    @staticmethod
    def validar_nit(nit):
        """
        Valida formato de NIT boliviano

        Formato básico: números separados opcionalmente por guiones

        Args:
            nit: NIT a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str)
        """
        if not nit:
            return False, "El NIT no puede estar vacío"

        # Eliminar espacios y guiones
        nit_limpio = nit.replace('-', '').replace(' ', '').strip()

        # Debe tener solo dígitos
        if not nit_limpio.isdigit():
            return False, "El NIT debe contener solo números"

        # Debe tener al menos 5 dígitos
        if len(nit_limpio) < 5:
            return False, "El NIT debe tener al menos 5 dígitos"

        return True, "NIT válido"

    @staticmethod
    def validar_telefono_boliviano(telefono):
        """
        Valida formato de teléfono boliviano

        Formatos aceptados:
        - 71234567 (8 dígitos, celular)
        - 4-1234567 (con código de área)
        - +591 71234567

        Args:
            telefono: Teléfono a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str)
        """
        if not telefono:
            return True, ""  # Teléfono es opcional

        # Eliminar espacios, guiones y paréntesis
        telefono_limpio = re.sub(r'[\s\-\(\)]', '', telefono)

        # Eliminar prefijo internacional
        if telefono_limpio.startswith('+591'):
            telefono_limpio = telefono_limpio[4:]
        elif telefono_limpio.startswith('591'):
            telefono_limpio = telefono_limpio[3:]

        # Debe tener solo dígitos ahora
        if not telefono_limpio.isdigit():
            return False, "El teléfono debe contener solo números"

        # Debe tener entre 7 y 8 dígitos
        if len(telefono_limpio) < 7 or len(telefono_limpio) > 8:
            return False, "El teléfono debe tener 7 u 8 dígitos"

        return True, "Teléfono válido"

    @staticmethod
    def validar_placa_boliviana(placa):
        """
        Valida formato de placa vehicular boliviana

        Formato: 1234-ABC o 1234ABC (4 dígitos + 3 letras)

        Args:
            placa: Placa a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str)
        """
        if not placa:
            return False, "La placa no puede estar vacía"

        # Eliminar espacios y guiones
        placa_limpia = placa.replace('-', '').replace(' ', '').strip().upper()

        # Patrón: 4 dígitos + 3 letras
        patron = r'^\d{4}[A-Z]{3}$'
        if not re.match(patron, placa_limpia):
            return False, "Formato de placa inválido. Ej: 1234-ABC"

        return True, "Placa válida"

    @staticmethod
    def validar_email(email):
        """
        Valida formato de correo electrónico

        Args:
            email: Email a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str)
        """
        if not email:
            return False, "El correo no puede estar vacío"

        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, email):
            return False, "Formato de correo electrónico inválido"

        return True, "Email válido"

    @staticmethod
    def validar_precio(precio):
        """
        Valida que el precio sea un número positivo

        Args:
            precio: Precio a validar (puede ser string o número)

        Returns:
            tuple: (es_valido: bool, mensaje: str, precio_float: float o None)
        """
        try:
            precio_float = float(precio)
            if precio_float <= 0:
                return False, "El precio debe ser mayor a cero", None
            if precio_float > 999999.99:
                return False, "El precio es demasiado alto", None
            return True, "Precio válido", precio_float
        except (ValueError, TypeError):
            return False, "El precio debe ser un número válido", None

    @staticmethod
    def validar_capacidad(capacidad):
        """
        Valida la capacidad de un vehículo

        Args:
            capacidad: Capacidad a validar

        Returns:
            tuple: (es_valido: bool, mensaje: str, capacidad_int: int o None)
        """
        try:
            capacidad_int = int(capacidad)
            if capacidad_int < 10:
                return False, "La capacidad debe ser al menos 10 asientos", None
            if capacidad_int > 100:
                return False, "La capacidad no puede exceder 100 asientos", None
            return True, "Capacidad válida", capacidad_int
        except (ValueError, TypeError):
            return False, "La capacidad debe ser un número entero", None

    @staticmethod
    def formatear_telefono(telefono):
        """
        Formatea un teléfono boliviano al formato estándar

        Args:
            telefono: Teléfono a formatear

        Returns:
            Teléfono formateado o el original si no se puede formatear
        """
        if not telefono:
            return telefono

        # Eliminar todo excepto dígitos
        solo_digitos = re.sub(r'\D', '', telefono)

        # Eliminar prefijo 591 si existe
        if solo_digitos.startswith('591'):
            solo_digitos = solo_digitos[3:]

        return solo_digitos

    @staticmethod
    def formatear_placa(placa):
        """
        Formatea una placa al formato estándar 1234-ABC

        Args:
            placa: Placa a formatear

        Returns:
            Placa formateada o la original si no se puede formatear
        """
        if not placa:
            return placa

        # Eliminar espacios y guiones
        placa_limpia = placa.replace('-', '').replace(' ', '').strip().upper()

        # Si tiene el formato correcto, agregar guión
        if len(placa_limpia) == 7 and placa_limpia[:4].isdigit() and placa_limpia[4:].isalpha():
            return f"{placa_limpia[:4]}-{placa_limpia[4:]}"

        return placa
