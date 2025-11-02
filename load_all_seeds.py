"""Script para cargar todos los seeds sin problemas de encoding"""
import sys
import os

# Configurar encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Agregar directorio raíz al path
sys.path.insert(0, os.path.dirname(__file__))

from config.database import Database
from models.usuario import Usuario
from models.cliente import Cliente
from models.chofer import Chofer
from models.vehiculo import Vehiculo
from models.ruta import Ruta
from models.asiento import Asiento
from models.viaje import Viaje
from models.viaje_chofer import ViajeChofer
import bcrypt
from datetime import datetime, timedelta
import random

def seed_usuarios():
    """Crea usuarios iniciales"""
    print("Creando usuarios...")

    usuarios = [
        {
            'nombre': 'Administrador Principal',
            'correo': 'admin@copacabana.bo',
            'contraseña': 'admin123',
            'rol': 'Administrador'
        },
        {
            'nombre': 'Juan Pérez Mamani',
            'correo': 'vendedor1@copacabana.bo',
            'contraseña': 'vendedor123',
            'rol': 'Vendedor'
        },
        {
            'nombre': 'María López Quispe',
            'correo': 'vendedor2@copacabana.bo',
            'contraseña': 'vendedor123',
            'rol': 'Vendedor'
        }
    ]

    for u in usuarios:
        try:
            Usuario.crear(u['nombre'], u['correo'], u['contraseña'], u['rol'])
            print(f"  - Usuario creado: {u['correo']}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_clientes():
    """Crea clientes"""
    print("Creando clientes...")

    clientes = [
        ('Carlos', 'Mendoza Vargas', 'CI', '7654321-OR', '77123456'),
        ('Ana María', 'Gutiérrez López', 'CI', '8234567-OR', '77234567'),
        ('Roberto', 'Fernández Mamani', 'CI', '9345678-OR', '77345678'),
    ]

    for c in clientes:
        try:
            Cliente.crear(c[0], c[1], c[2], c[3], c[4])
            print(f"  - Cliente creado: {c[0]} {c[1]}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_choferes():
    """Crea choferes"""
    print("Creando choferes...")

    choferes = [
        ('Juan Carlos Pérez Mamani', '5678901-OR', '71234567', 'LIC-PROF-001'),
        ('Pedro Antonio López Quispe', '6789012-OR', '72345678', 'LIC-PROF-002'),
        ('José Luis Fernández Calle', '7890123-OR', '73456789', 'LIC-PROF-003'),
    ]

    for ch in choferes:
        try:
            Chofer.crear(ch[0], ch[1], ch[2], ch[3])
            print(f"  - Chofer creado: {ch[0]}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_vehiculos():
    """Crea vehículos"""
    print("Creando vehículos...")

    vehiculos = [
        ('1234-ABC', 40, 'Semicama', 'Activo', 'Volvo', '9700', 2020),
        ('5678-DEF', 36, 'Cama', 'Activo', 'Mercedes-Benz', 'O500', 2021),
        ('9012-GHI', 44, 'Normal', 'Activo', 'Scania', 'K360', 2019),
    ]

    for v in vehiculos:
        try:
            Vehiculo.crear(v[0], v[1], v[2], v[3], v[4], v[5], v[6])
            print(f"  - Vehículo creado: {v[0]} - {v[4]} {v[5]}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_rutas():
    """Crea rutas"""
    print("Creando rutas...")

    rutas = [
        ('Oruro - La Paz', 'Oruro', 'La Paz', 'Semicama', 25.00, 3.0, 'Activa'),
        ('Oruro - Cochabamba', 'Oruro', 'Cochabamba', 'Semicama', 40.00, 4.0, 'Activa'),
        ('Cochabamba - Santa Cruz', 'Cochabamba', 'Santa Cruz', 'Cama', 100.00, 8.0, 'Activa'),
    ]

    for r in rutas:
        try:
            Ruta.crear(r[0], r[1], r[2], r[3], r[4], r[5], r[6])
            print(f"  - Ruta creada: {r[0]}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_asientos():
    """Crea asientos para los vehículos"""
    print("Creando asientos...")

    vehiculos = Vehiculo.obtener_todos()

    for vehiculo in vehiculos:
        try:
            nro = 1
            filas = vehiculo.capacidad // 4

            for fila in range(1, filas + 1):
                # Lado izquierdo
                Asiento.crear(vehiculo.id, nro, 'Ventana', 1, fila, 1)
                nro += 1
                Asiento.crear(vehiculo.id, nro, 'Pasillo', 1, fila, 2)
                nro += 1
                # Lado derecho
                Asiento.crear(vehiculo.id, nro, 'Pasillo', 1, fila, 3)
                nro += 1
                Asiento.crear(vehiculo.id, nro, 'Ventana', 1, fila, 4)
                nro += 1

            print(f"  - Asientos creados para vehículo {vehiculo.placa}: {vehiculo.capacidad}")
        except Exception as e:
            print(f"  - Error: {e}")

def seed_viajes():
    """Crea viajes"""
    print("Creando viajes...")

    rutas = Ruta.obtener_activas()
    vehiculos = Vehiculo.obtener_todos()
    choferes = Chofer.obtener_todos()

    if not rutas or not vehiculos or not choferes:
        print("  - No hay datos suficientes para crear viajes")
        return

    hoy = datetime.now().date()

    for i in range(10):  # Crear 10 viajes
        try:
            ruta = random.choice(rutas)
            vehiculo = random.choice([v for v in vehiculos if v.estado == 'Activo'])
            chofer = random.choice(choferes)

            fecha = hoy + timedelta(days=random.randint(1, 30))
            hora = f"{random.randint(6, 22):02d}:00:00"

            viaje_id = Viaje.crear(
                ruta.id,
                vehiculo.id,
                fecha,
                hora,
                ruta.precio_base,
                'Programado'
            )

            if viaje_id:
                ViajeChofer.asignar_chofer(viaje_id, chofer.id, 'Principal')
                print(f"  - Viaje creado: {ruta.descripcion} - {fecha} {hora}")
        except Exception as e:
            print(f"  - Error: {e}")

def main():
    """Función principal"""
    try:
        print("="*60)
        print("CARGANDO SEEDS - SISTEMA COPACABANA")
        print("="*60)

        Database.inicializar_pool()

        seed_usuarios()
        seed_clientes()
        seed_choferes()
        seed_vehiculos()
        seed_rutas()
        seed_asientos()
        seed_viajes()

        print("="*60)
        print("SEEDS CARGADOS EXITOSAMENTE!")
        print("="*60)

    except Exception as e:
        print(f"Error general: {e}")
    finally:
        Database.cerrar_pool()

if __name__ == "__main__":
    main()
