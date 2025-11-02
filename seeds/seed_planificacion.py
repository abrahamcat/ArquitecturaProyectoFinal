"""
Script de Seed - Planificación (Choferes, Vehículos, Rutas, Asientos)
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import Database
from models.chofer import Chofer
from models.vehiculo import Vehiculo
from models.ruta import Ruta
from models.asiento import Asiento


def seed_choferes():
    """Crea choferes de ejemplo"""
    print("Poblando choferes...")

    choferes = [
        {"nombre": "Carlos Mamani López", "ci": "5234567-4OR", "telefono": "72345678", "licencia": "LIC-2015-0001"},
        {"nombre": "Juan Quispe Torres", "ci": "6123456-4OR", "telefono": "71234567", "licencia": "LIC-2016-0002"},
        {"nombre": "Pedro Condori Flores", "ci": "7234561-4OR", "telefono": "73456789", "licencia": "LIC-2017-0003"},
        {"nombre": "Luis Choque Mamani", "ci": "8901234-4OR", "telefono": "74123456", "licencia": "LIC-2018-0004"},
        {"nombre": "Roberto Pérez Castro", "ci": "3456789-2LP", "telefono": "75678901", "licencia": "LIC-2019-0005"},
        {"nombre": "Fernando Vega Salazar", "ci": "4567891-2LP", "telefono": "76789012", "licencia": "LIC-2020-0006"},
        {"nombre": "Miguel Huanca Nina", "ci": "5678902-5PT", "telefono": "77890123", "licencia": "LIC-2021-0007"},
        {"nombre": "Daniel Suárez Rocha", "ci": "6789013-7SC", "telefono": "78901234", "licencia": "LIC-2022-0008"},
        {"nombre": "Andrés Montaño Silva", "ci": "7890124-1CH", "telefono": "79012345", "licencia": "LIC-2023-0009"},
        {"nombre": "Ricardo Pinto Delgado", "ci": "8901235-6TJ", "telefono": "70123456", "licencia": "LIC-2024-0010"},
    ]

    contador = 0
    for ch in choferes:
        if not Chofer.obtener_por_ci(ch["ci"]):
            if Chofer.crear(ch["nombre"], ch["ci"], ch["telefono"], ch["licencia"]):
                print(f"  ✓ Chofer: {ch['nombre']}")
                contador += 1

    print(f"{contador} choferes poblados\n")


def seed_vehiculos():
    """Crea vehículos de ejemplo"""
    print("Poblando vehículos...")

    vehiculos = [
        {"placa": "1234-ABC", "capacidad": 40, "tipo": "Normal", "estado": "Activo", "marca": "Volvo", "modelo": "9700", "año": 2020},
        {"placa": "2345-BCD", "capacidad": 44, "tipo": "Normal", "estado": "Activo", "marca": "Mercedes-Benz", "modelo": "OF-1721", "año": 2019},
        {"placa": "3456-CDE", "capacidad": 36, "tipo": "Semicama", "estado": "Activo", "marca": "Scania", "modelo": "K360", "año": 2021},
        {"placa": "4567-DEF", "capacidad": 38, "tipo": "Semicama", "estado": "Activo", "marca": "Volvo", "modelo": "B11R", "año": 2022},
        {"placa": "5678-EFG", "capacidad": 30, "tipo": "Cama", "estado": "Activo", "marca": "Mercedes-Benz", "modelo": "O500", "año": 2021},
        {"placa": "6789-FGH", "capacidad": 28, "tipo": "Cama", "estado": "Activo", "marca": "Scania", "modelo": "K410", "año": 2023},
        {"placa": "7890-GHI", "capacidad": 24, "tipo": "Suite", "estado": "Activo", "marca": "Volvo", "modelo": "9900", "año": 2023},
        {"placa": "8901-HIJ", "capacidad": 42, "tipo": "Normal", "estado": "Mantenimiento", "marca": "Yutong", "modelo": "ZK6129H", "año": 2018},
        {"placa": "9012-IJK", "capacidad": 40, "tipo": "Semicama", "estado": "Activo", "marca": "Volvo", "modelo": "9700", "año": 2020},
        {"placa": "1023-JKL", "capacidad": 32, "tipo": "Cama", "estado": "Activo", "marca": "Scania", "modelo": "K450", "año": 2022},
    ]

    contador = 0
    ids_vehiculos = []
    for v in vehiculos:
        if not Vehiculo.obtener_por_placa(v["placa"]):
            id_v = Vehiculo.crear(v["placa"], v["capacidad"], v["tipo"], v["estado"],
                                  v["marca"], v["modelo"], v["año"])
            if id_v:
                print(f"  ✓ Vehículo: {v['placa']} - {v['marca']} {v['modelo']} ({v['tipo']})")
                ids_vehiculos.append((id_v, v["capacidad"]))
                contador += 1

    print(f"{contador} vehículos poblados\n")
    return ids_vehiculos


def seed_asientos(vehiculos_ids):
    """Genera asientos para los vehículos"""
    print("Generando asientos...")

    contador = 0
    for id_vehiculo, capacidad in vehiculos_ids:
        if Asiento.generar_automatico(id_vehiculo, capacidad):
            print(f"  ✓ {capacidad} asientos generados para vehículo ID {id_vehiculo}")
            contador += capacidad

    print(f"{contador} asientos generados\n")


def seed_rutas():
    """Crea rutas desde Oruro"""
    print("Poblando rutas...")

    rutas = [
        {"desc": "Oruro - La Paz", "origen": "Oruro", "destino": "La Paz", "tipo": "Normal",
         "precio": 30.00, "duracion": 3.5},
        {"desc": "Oruro - La Paz (Semicama)", "origen": "Oruro", "destino": "La Paz", "tipo": "Semicama",
         "precio": 45.00, "duracion": 3.5},
        {"desc": "Oruro - Cochabamba", "origen": "Oruro", "destino": "Cochabamba", "tipo": "Normal",
         "precio": 25.00, "duracion": 3.0},
        {"desc": "Oruro - Cochabamba (Semicama)", "origen": "Oruro", "destino": "Cochabamba", "tipo": "Semicama",
         "precio": 40.00, "duracion": 3.0},
        {"desc": "Oruro - Santa Cruz", "origen": "Oruro", "destino": "Santa Cruz", "tipo": "Semicama",
         "precio": 80.00, "duracion": 8.0},
        {"desc": "Oruro - Santa Cruz (Cama)", "origen": "Oruro", "destino": "Santa Cruz", "tipo": "Cama",
         "precio": 120.00, "duracion": 8.0},
        {"desc": "Oruro - Potosí", "origen": "Oruro", "destino": "Potosí", "tipo": "Normal",
         "precio": 35.00, "duracion": 4.0},
        {"desc": "Oruro - Sucre", "origen": "Oruro", "destino": "Sucre", "tipo": "Semicama",
         "precio": 60.00, "duracion": 6.0},
        {"desc": "Oruro - Sucre (Cama)", "origen": "Oruro", "destino": "Sucre", "tipo": "Cama",
         "precio": 90.00, "duracion": 6.0},
        {"desc": "Oruro - Tarija", "origen": "Oruro", "destino": "Tarija", "tipo": "Cama",
         "precio": 140.00, "duracion": 10.0},
        {"desc": "Oruro - Uyuni", "origen": "Oruro", "destino": "Uyuni", "tipo": "Normal",
         "precio": 45.00, "duracion": 5.0},
        {"desc": "Oruro - Copacabana", "origen": "Oruro", "destino": "Copacabana", "tipo": "Semicama",
         "precio": 55.00, "duracion": 5.5},
    ]

    contador = 0
    for r in rutas:
        id_ruta = Ruta.crear(r["desc"], r["origen"], r["destino"], r["tipo"],
                            r["precio"], r["duracion"], "Activa")
        if id_ruta:
            print(f"  ✓ Ruta: {r['desc']} - Bs. {r['precio']}")
            contador += 1

    print(f"{contador} rutas pobladas\n")


def main():
    """Función principal"""
    print("=" * 60)
    print("SEED DE PLANIFICACIÓN - COPACABANA")
    print("=" * 60)
    print()

    try:
        Database.inicializar_pool()
        print("✓ Conexión establecida\n")
    except Exception as e:
        print(f"✗ Error de conexión: {e}")
        sys.exit(1)

    try:
        seed_choferes()
        vehiculos_ids = seed_vehiculos()
        seed_asientos(vehiculos_ids)
        seed_rutas()

        print("=" * 60)
        print("SEED DE PLANIFICACIÓN COMPLETADO")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    finally:
        Database.cerrar_pool()
        print("\nConexión cerrada")


if __name__ == "__main__":
    main()
