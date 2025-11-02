"""
Seed de Viajes
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
Genera viajes de ejemplo para los próximos 30 días
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import Database, ejecutar_query
from datetime import date, timedelta
import random


def poblar_viajes():
    """Genera viajes de ejemplo para los próximos 30 días"""
    print("=" * 60)
    print("GENERANDO VIAJES DE EJEMPLO - PRÓXIMOS 30 DÍAS")
    print("=" * 60)

    # Obtener rutas activas
    query_rutas = "SELECT id, origen, destino, precio_base FROM rutas WHERE estado = 'Activa'"
    rutas = ejecutar_query(query_rutas, fetchall=True)

    if not rutas:
        print("❌ No hay rutas disponibles. Ejecute seed_planificacion.py primero.")
        return

    print(f"\n✓ Rutas disponibles: {len(rutas)}")

    # Obtener vehículos activos
    query_vehiculos = "SELECT id, placa, tipo FROM vehiculos WHERE estado = 'Activo'"
    vehiculos = ejecutar_query(query_vehiculos, fetchall=True)

    if not vehiculos:
        print("❌ No hay vehículos disponibles. Ejecute seed_planificacion.py primero.")
        return

    print(f"✓ Vehículos disponibles: {len(vehiculos)}")

    # Obtener choferes
    query_choferes = "SELECT id, nombre, ci FROM choferes"
    choferes = ejecutar_query(query_choferes, fetchall=True)

    if not choferes or len(choferes) < 2:
        print("❌ No hay suficientes choferes disponibles. Ejecute seed_planificacion.py primero.")
        return

    print(f"✓ Choferes disponibles: {len(choferes)}")

    # Configuración de horarios (diferentes frecuencias por ruta)
    horarios = [
        "06:00", "07:30", "09:00", "10:30", "12:00",
        "14:00", "16:00", "18:00", "20:00", "21:30"
    ]

    # Rutas principales con mayor frecuencia (diarias)
    rutas_principales = [
        ('Oruro', 'La Paz'),
        ('Oruro', 'Cochabamba'),
        ('Oruro', 'Santa Cruz')
    ]

    # Rutas secundarias (3-4 veces por semana)
    rutas_secundarias = [
        ('Oruro', 'Potosí'),
        ('Oruro', 'Sucre'),
        ('Oruro', 'Tarija')
    ]

    fecha_inicio = date.today()
    viajes_creados = 0
    asignaciones_creadas = 0

    print("\nGenerando viajes...")

    for dia in range(30):
        fecha_viaje = fecha_inicio + timedelta(days=dia)

        for ruta in rutas:
            id_ruta, origen, destino, precio_base = ruta
            ruta_tuple = (origen, destino)

            # Determinar si se crea viaje este día
            crear_viaje = False

            if ruta_tuple in rutas_principales:
                # Rutas principales: diarias
                crear_viaje = True
                num_viajes_dia = 2  # 2 viajes por día
            elif ruta_tuple in rutas_secundarias:
                # Rutas secundarias: 3-4 días por semana
                crear_viaje = random.random() < 0.5
                num_viajes_dia = 1
            else:
                # Otras rutas: 2-3 días por semana
                crear_viaje = random.random() < 0.35
                num_viajes_dia = 1

            if not crear_viaje:
                continue

            # Crear viajes para este día
            for _ in range(num_viajes_dia):
                # Seleccionar vehículo aleatorio
                vehiculo = random.choice(vehiculos)
                id_vehiculo, placa, tipo_vehiculo = vehiculo

                # Seleccionar horario aleatorio
                hora_salida = random.choice(horarios)

                # Calcular precio (variación del +/- 10% sobre precio base)
                variacion = random.uniform(0.9, 1.1)
                precio = float(precio_base) * variacion

                # Crear viaje
                query_viaje = """
                    INSERT INTO viajes (id_ruta, id_vehiculo, fecha_salida, hora_salida, precio, estado)
                    VALUES (%s, %s, %s, %s, %s, 'Programado')
                    RETURNING id
                """
                resultado = ejecutar_query(
                    query_viaje,
                    (id_ruta, id_vehiculo, fecha_viaje, hora_salida, precio),
                    fetchone=True
                )

                if resultado:
                    id_viaje = resultado[0]
                    viajes_creados += 1

                    # Asignar chofer principal
                    chofer_principal = random.choice(choferes)
                    query_chofer_principal = """
                        INSERT INTO viaje_choferes (id_viaje, id_chofer, rol)
                        VALUES (%s, %s, 'Principal')
                    """
                    ejecutar_query(query_chofer_principal, (id_viaje, chofer_principal[0]))
                    asignaciones_creadas += 1

                    # 30% de probabilidad de tener chofer acompañante
                    if random.random() < 0.3:
                        # Seleccionar otro chofer diferente
                        choferes_disponibles = [c for c in choferes if c[0] != chofer_principal[0]]
                        if choferes_disponibles:
                            chofer_acompanante = random.choice(choferes_disponibles)
                            query_chofer_acomp = """
                                INSERT INTO viaje_choferes (id_viaje, id_chofer, rol)
                                VALUES (%s, %s, 'Acompañante')
                            """
                            ejecutar_query(query_chofer_acomp, (id_viaje, chofer_acompanante[0]))
                            asignaciones_creadas += 1

        # Mostrar progreso cada 5 días
        if (dia + 1) % 5 == 0:
            print(f"  ✓ Día {dia + 1}/30 completado")

    print("\n" + "=" * 60)
    print("RESUMEN")
    print("=" * 60)
    print(f"✓ Viajes creados: {viajes_creados}")
    print(f"✓ Asignaciones de choferes: {asignaciones_creadas}")
    print(f"✓ Periodo: {fecha_inicio.strftime('%d/%m/%Y')} - {(fecha_inicio + timedelta(days=29)).strftime('%d/%m/%Y')}")
    print("\n✅ Seed de viajes completado exitosamente!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        # Inicializar pool de conexiones
        Database.inicializar_pool()
        print("✓ Conexión a base de datos establecida\n")

        # Poblar viajes
        poblar_viajes()

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

    finally:
        # Cerrar pool de conexiones
        Database.cerrar_pool()
        print("\n✓ Conexión cerrada")
