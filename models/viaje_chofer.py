"""
Modelo ViajeChofer
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

from config.database import ejecutar_query


class ViajeChofer:
    """Modelo para la relación muchos a muchos entre viajes y choferes"""

    ROLES = ['Principal', 'Acompañante']

    def __init__(self, id=None, id_viaje=None, id_chofer=None, rol=None):
        self.id = id
        self.id_viaje = id_viaje
        self.id_chofer = id_chofer
        self.rol = rol

    @staticmethod
    def asignar_chofer(id_viaje, id_chofer, rol='Principal'):
        """Asigna un chofer a un viaje"""
        try:
            query = """
                INSERT INTO viaje_choferes (id_viaje, id_chofer, rol)
                VALUES (%s, %s, %s)
                RETURNING id
            """
            resultado = ejecutar_query(
                query,
                (id_viaje, id_chofer, rol),
                fetchone=True
            )
            return resultado[0] if resultado else None

        except Exception as e:
            print(f"Error al asignar chofer: {e}")
            return None

    @staticmethod
    def obtener_choferes_viaje(id_viaje):
        """Obtiene todos los choferes asignados a un viaje"""
        try:
            query = """
                SELECT vc.id, vc.id_viaje, vc.id_chofer, vc.rol,
                       c.nombre, c.ci, c.licencia_conducir
                FROM viaje_choferes vc
                JOIN choferes c ON vc.id_chofer = c.id
                WHERE vc.id_viaje = %s
                ORDER BY
                    CASE vc.rol
                        WHEN 'Principal' THEN 1
                        WHEN 'Acompañante' THEN 2
                    END
            """
            resultados = ejecutar_query(query, (id_viaje,), fetchall=True)

            choferes = []
            if resultados:
                for fila in resultados:
                    choferes.append({
                        'id': fila[0],
                        'id_viaje': fila[1],
                        'id_chofer': fila[2],
                        'rol': fila[3],
                        'nombre': fila[4],
                        'ci': fila[5],
                        'licencia': fila[6]
                    })
            return choferes

        except Exception as e:
            print(f"Error al obtener choferes del viaje: {e}")
            return []

    @staticmethod
    def remover_chofer(id_viaje, id_chofer):
        """Remueve un chofer de un viaje"""
        try:
            query = "DELETE FROM viaje_choferes WHERE id_viaje = %s AND id_chofer = %s"
            ejecutar_query(query, (id_viaje, id_chofer))
            return True

        except Exception as e:
            print(f"Error al remover chofer: {e}")
            return False

    @staticmethod
    def remover_todos_choferes(id_viaje):
        """Remueve todos los choferes de un viaje"""
        try:
            query = "DELETE FROM viaje_choferes WHERE id_viaje = %s"
            ejecutar_query(query, (id_viaje,))
            return True

        except Exception as e:
            print(f"Error al remover choferes: {e}")
            return False

    def __repr__(self):
        return f"ViajeChofer(id_viaje={self.id_viaje}, id_chofer={self.id_chofer}, rol='{self.rol}')"
