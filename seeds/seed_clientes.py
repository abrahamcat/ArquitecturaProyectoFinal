"""
Script de Seed - Clientes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import Database
from models.cliente import Cliente


def seed_clientes():
    """Crea clientes de ejemplo con datos bolivianos"""
    print("Poblando clientes...")

    clientes = [
        # Clientes de Oruro (departamento 4)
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
        },
        {
            "nombres": "Ana Lucía",
            "apellidos": "Gutierrez Sánchez",
            "tipo_documento": "CI",
            "numero_documento": "7234561-4OR",
            "telefono": "74123456"
        },
        {
            "nombres": "Luis Fernando",
            "apellidos": "Rojas Vargas",
            "tipo_documento": "CI",
            "numero_documento": "8901234-4OR",
            "telefono": "75678901"
        },
        # Clientes de La Paz (departamento 2)
        {
            "nombres": "Carlos Alberto",
            "apellidos": "Pérez López",
            "tipo_documento": "CI",
            "numero_documento": "3456789-2LP",
            "telefono": "76789012"
        },
        {
            "nombres": "Rosa María",
            "apellidos": "Condori Apaza",
            "tipo_documento": "CI",
            "numero_documento": "4567891-2LP",
            "telefono": "77890123"
        },
        {
            "nombres": "Jorge Luis",
            "apellidos": "Fernández Castro",
            "tipo_documento": "CI",
            "numero_documento": "5678902-2LP",
            "telefono": "78901234"
        },
        # Clientes de Cochabamba (departamento 3)
        {
            "nombres": "Sandra Patricia",
            "apellidos": "Morales Ríos",
            "tipo_documento": "CI",
            "numero_documento": "6789013-3CB",
            "telefono": "79012345"
        },
        {
            "nombres": "Roberto Carlos",
            "apellidos": "Vega Salazar",
            "tipo_documento": "CI",
            "numero_documento": "7890124-3CB",
            "telefono": "70123456"
        },
        {
            "nombres": "Claudia Beatriz",
            "apellidos": "Torrez Medina",
            "tipo_documento": "CI",
            "numero_documento": "8901235-3CB",
            "telefono": "71234568"
        },
        # Clientes de Santa Cruz (departamento 7)
        {
            "nombres": "Daniel Alejandro",
            "apellidos": "Suárez Rocha",
            "tipo_documento": "CI",
            "numero_documento": "9012346-7SC",
            "telefono": "72345679"
        },
        {
            "nombres": "Gabriela Andrea",
            "apellidos": "Méndez Quiroga",
            "tipo_documento": "CI",
            "numero_documento": "1234568-7SC",
            "telefono": "73456780"
        },
        {
            "nombres": "Fernando José",
            "apellidos": "Cortez Aguilar",
            "tipo_documento": "CI",
            "numero_documento": "2345679-7SC",
            "telefono": "74567891"
        },
        # Clientes de Potosí (departamento 5)
        {
            "nombres": "Silvia Roxana",
            "apellidos": "Chambi Ticona",
            "tipo_documento": "CI",
            "numero_documento": "3456780-5PT",
            "telefono": "75678902"
        },
        {
            "nombres": "Miguel Ángel",
            "apellidos": "Huanca Nina",
            "tipo_documento": "CI",
            "numero_documento": "4567892-5PT",
            "telefono": "76789013"
        },
        # Clientes de Sucre/Chuquisaca (departamento 1)
        {
            "nombres": "Patricia Vanessa",
            "apellidos": "Calle Mercado",
            "tipo_documento": "CI",
            "numero_documento": "5678903-1CH",
            "telefono": "77890124"
        },
        {
            "nombres": "Andrés Felipe",
            "apellidos": "Montaño Silva",
            "tipo_documento": "CI",
            "numero_documento": "6789014-1CH",
            "telefono": "78901235"
        },
        # Clientes de Tarija (departamento 6)
        {
            "nombres": "Verónica Isabel",
            "apellidos": "Ruiz Delgado",
            "tipo_documento": "CI",
            "numero_documento": "7890125-6TJ",
            "telefono": "79012346"
        },
        {
            "nombres": "Ricardo Antonio",
            "apellidos": "Pinto Maldonado",
            "tipo_documento": "CI",
            "numero_documento": "8901236-6TJ",
            "telefono": "70123457"
        },
        # Clientes adicionales de Oruro
        {
            "nombres": "Juana Marta",
            "apellidos": "Laura Yujra",
            "tipo_documento": "CI",
            "numero_documento": "9012347-4OR",
            "telefono": "71234569"
        },
        {
            "nombres": "Ramiro Edmundo",
            "apellidos": "Escalante Poma",
            "tipo_documento": "CI",
            "numero_documento": "1234569-4OR",
            "telefono": "72345680"
        },
        {
            "nombres": "Carla Mariela",
            "apellidos": "Alarcón Bravo",
            "tipo_documento": "CI",
            "numero_documento": "2345680-4OR",
            "telefono": "73456791"
        },
        {
            "nombres": "Oscar Enrique",
            "apellidos": "Salinas Ramos",
            "tipo_documento": "CI",
            "numero_documento": "3456791-4OR",
            "telefono": "74567892"
        },
        {
            "nombres": "Mónica Alejandra",
            "apellidos": "Cruz Paredes",
            "tipo_documento": "CI",
            "numero_documento": "4567893-4OR",
            "telefono": "75678903"
        },
        # Algunos clientes con NIT (empresas/agencias)
        {
            "nombres": "Empresa",
            "apellidos": "Turismo Bolivia SRL",
            "tipo_documento": "NIT",
            "numero_documento": "1025437018",
            "telefono": "4-5250000"
        },
        {
            "nombres": "Agencia",
            "apellidos": "Viajes del Sur",
            "tipo_documento": "NIT",
            "numero_documento": "2034567892",
            "telefono": "4-5260000"
        },
        {
            "nombres": "Cooperativa",
            "apellidos": "Transporte Minero",
            "tipo_documento": "NIT",
            "numero_documento": "3045678903",
            "telefono": "4-5270000"
        },
        # Más clientes individuales
        {
            "nombres": "Jhonny Alex",
            "apellidos": "Callisaya Patzi",
            "tipo_documento": "CI",
            "numero_documento": "5678904-4OR",
            "telefono": "76789014"
        },
        {
            "nombres": "Maritza Guadalupe",
            "apellidos": "Arias Gómez",
            "tipo_documento": "CI",
            "numero_documento": "6789015-4OR",
            "telefono": "77890125"
        },
        {
            "nombres": "Freddy Marcelo",
            "apellidos": "Copa Chávez",
            "tipo_documento": "CI",
            "numero_documento": "7890126-4OR",
            "telefono": "78901236"
        }
    ]

    contador = 0
    for cliente_data in clientes:
        # Verificar si el cliente ya existe
        cliente_existente = Cliente.obtener_por_documento(cliente_data["numero_documento"])
        if cliente_existente:
            print(f"  - Cliente {cliente_data['numero_documento']} ya existe, omitiendo...")
            continue

        # Crear cliente
        id_cliente = Cliente.crear(
            nombres=cliente_data["nombres"],
            apellidos=cliente_data["apellidos"],
            tipo_documento=cliente_data["tipo_documento"],
            numero_documento=cliente_data["numero_documento"],
            telefono=cliente_data.get("telefono")
        )

        if id_cliente:
            nombre_completo = f"{cliente_data['nombres']} {cliente_data['apellidos']}"
            print(f"  ✓ Cliente creado: {nombre_completo} ({cliente_data['numero_documento']})")
            contador += 1
        else:
            print(f"  ✗ Error al crear cliente: {cliente_data['nombres']}")

    print(f"\n{contador} clientes poblados correctamente\n")


def main():
    """Función principal del script"""
    print("=" * 60)
    print("SEED DE CLIENTES - COPACABANA")
    print("=" * 60)
    print()

    # Verificar conexión
    try:
        Database.inicializar_pool()
        print("✓ Conexión a la base de datos establecida\n")
    except Exception as e:
        print(f"✗ Error al conectar a la base de datos: {e}")
        sys.exit(1)

    # Poblar clientes
    try:
        seed_clientes()

        print("=" * 60)
        print("SEED DE CLIENTES COMPLETADO")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error durante el seed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    finally:
        Database.cerrar_pool()
        print("\nConexión cerrada")


if __name__ == "__main__":
    main()
