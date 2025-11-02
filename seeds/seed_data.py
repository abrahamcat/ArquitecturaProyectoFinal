"""
Script de Seed - Poblar Datos Iniciales
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import Database
from models.usuario import Usuario
from models.cliente import Cliente


def seed_usuarios():
    """Crea usuarios iniciales del sistema"""
    print("Poblando usuarios...")

    usuarios = [
        {
            "nombre": "Administrador Principal",
            "correo": "admin@copacabana.bo",
            "contraseña": "admin123",
            "rol": "Administrador"
        },
        {
            "nombre": "María González",
            "correo": "vendedor1@copacabana.bo",
            "contraseña": "vendedor123",
            "rol": "Vendedor"
        },
        {
            "nombre": "Juan Pérez",
            "correo": "vendedor2@copacabana.bo",
            "contraseña": "vendedor123",
            "rol": "Vendedor"
        }
    ]

    for usuario_data in usuarios:
        # Verificar si el usuario ya existe
        usuario_existente = Usuario.obtener_por_correo(usuario_data["correo"])
        if usuario_existente:
            print(f"  - Usuario {usuario_data['correo']} ya existe, omitiendo...")
            continue

        # Crear usuario
        id_usuario = Usuario.crear(
            nombre=usuario_data["nombre"],
            correo=usuario_data["correo"],
            contraseña=usuario_data["contraseña"],
            rol=usuario_data["rol"]
        )

        if id_usuario:
            print(f"  ✓ Usuario creado: {usuario_data['nombre']} ({usuario_data['rol']})")
        else:
            print(f"  ✗ Error al crear usuario: {usuario_data['nombre']}")

    print("Usuarios poblados correctamente\n")


def seed_clientes_basico():
    """Crea algunos clientes básicos de ejemplo"""
    print("Poblando clientes básicos...")

    clientes = [
        {
            "nombres": "Juan Carlos",
            "apellidos": "Mamani Condori",
            "tipo_documento": "CI",
            "numero_documento": "5234567-4OR",
            "telefono": "72345678"
        },
        {
            "nombres": "María Elena",
            "apellidos": "Quispe Flores",
            "tipo_documento": "CI",
            "numero_documento": "6123456-4OR",
            "telefono": "71234567"
        },
        {
            "nombres": "Pedro Pablo",
            "apellidos": "Choque Mamani",
            "tipo_documento": "CI",
            "numero_documento": "4567890-4OR",
            "telefono": "73456789"
        }
    ]

    contador = 0
    for cliente_data in clientes:
        cliente_existente = Cliente.obtener_por_documento(cliente_data["numero_documento"])
        if cliente_existente:
            print(f"  - Cliente {cliente_data['numero_documento']} ya existe, omitiendo...")
            continue

        id_cliente = Cliente.crear(
            nombres=cliente_data["nombres"],
            apellidos=cliente_data["apellidos"],
            tipo_documento=cliente_data["tipo_documento"],
            numero_documento=cliente_data["numero_documento"],
            telefono=cliente_data.get("telefono")
        )

        if id_cliente:
            nombre_completo = f"{cliente_data['nombres']} {cliente_data['apellidos']}"
            print(f"  ✓ Cliente creado: {nombre_completo}")
            contador += 1

    print(f"Clientes básicos poblados correctamente\n")


def verificar_conexion():
    """Verifica la conexión a la base de datos"""
    try:
        Database.inicializar_pool()
        print("✓ Conexión a la base de datos establecida")
        return True
    except Exception as e:
        print(f"✗ Error al conectar a la base de datos: {e}")
        print("\nVerifique que:")
        print("  1. PostgreSQL esté ejecutándose")
        print("  2. La base de datos 'copacabana' exista")
        print("  3. Las credenciales en .env sean correctas")
        print("  4. Las tablas hayan sido creadas (ejecutar create_tables.sql)")
        return False


def main():
    """Función principal del script de seed"""
    print("=" * 60)
    print("SEED DE DATOS INICIALES - COPACABANA")
    print("=" * 60)
    print()

    # Verificar conexión
    if not verificar_conexion():
        sys.exit(1)

    print()

    # Poblar datos
    try:
        seed_usuarios()
        seed_clientes_basico()

        print("=" * 60)
        print("SEED COMPLETADO EXITOSAMENTE")
        print("=" * 60)
        print("\nCredenciales de acceso:")
        print("-" * 60)
        print("ADMINISTRADOR:")
        print("  Correo: admin@copacabana.bo")
        print("  Contraseña: admin123")
        print()
        print("VENDEDORES:")
        print("  Correo: vendedor1@copacabana.bo")
        print("  Contraseña: vendedor123")
        print()
        print("  Correo: vendedor2@copacabana.bo")
        print("  Contraseña: vendedor123")
        print("-" * 60)
        print("\nPara poblar más clientes de ejemplo:")
        print("  python seeds/seed_clientes.py")
        print("-" * 60)

    except Exception as e:
        print(f"\n✗ Error durante el seed: {e}")
        sys.exit(1)

    finally:
        Database.cerrar_pool()
        print("\nConexión cerrada")


if __name__ == "__main__":
    main()
