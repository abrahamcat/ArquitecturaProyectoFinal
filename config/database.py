"""
Módulo de configuración de conexión a PostgreSQL
Sistema de Gestión de Venta de Pasajes - Empresa Copacabana
"""

import os
import psycopg2
from psycopg2 import pool
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


class Database:
    """Clase para gestionar la conexión a la base de datos PostgreSQL"""

    _connection_pool = None

    @classmethod
    def inicializar_pool(cls, minconn=1, maxconn=10):
        """
        Inicializa el pool de conexiones a la base de datos

        Args:
            minconn: Número mínimo de conexiones
            maxconn: Número máximo de conexiones
        """
        if cls._connection_pool is None:
            try:
                cls._connection_pool = psycopg2.pool.SimpleConnectionPool(
                    minconn,
                    maxconn,
                    database=os.getenv('DB_NAME', 'copacabana'),
                    user=os.getenv('DB_USER', 'postgres'),
                    password=os.getenv('DB_PASSWORD', '12345678'),
                    host=os.getenv('DB_HOST', 'localhost'),
                    port=os.getenv('DB_PORT', '5432')
                )
                print("Pool de conexiones creado exitosamente")
            except (Exception, psycopg2.DatabaseError) as error:
                print(f"Error al crear el pool de conexiones: {error}")
                raise

    @classmethod
    def obtener_conexion(cls):
        """
        Obtiene una conexión del pool

        Returns:
            Conexión de la base de datos
        """
        if cls._connection_pool is None:
            cls.inicializar_pool()
        return cls._connection_pool.getconn()

    @classmethod
    def liberar_conexion(cls, conexion):
        """
        Libera una conexión devolviéndola al pool

        Args:
            conexion: Conexión a liberar
        """
        if cls._connection_pool is not None:
            cls._connection_pool.putconn(conexion)

    @classmethod
    def cerrar_pool(cls):
        """Cierra todas las conexiones del pool"""
        if cls._connection_pool is not None:
            cls._connection_pool.closeall()
            cls._connection_pool = None
            print("Pool de conexiones cerrado")


def ejecutar_query(query, params=None, fetchone=False, fetchall=False):
    """
    Ejecuta una query y maneja la conexión automáticamente

    Args:
        query: Query SQL a ejecutar
        params: Parámetros de la query (opcional)
        fetchone: Si True, retorna un solo resultado
        fetchall: Si True, retorna todos los resultados

    Returns:
        Resultado de la query o None
    """
    conexion = None
    cursor = None
    resultado = None

    try:
        conexion = Database.obtener_conexion()
        cursor = conexion.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        if fetchone:
            resultado = cursor.fetchone()
        elif fetchall:
            resultado = cursor.fetchall()

        conexion.commit()

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error al ejecutar query: {error}")
        if conexion:
            conexion.rollback()
        raise

    finally:
        if cursor:
            cursor.close()
        if conexion:
            Database.liberar_conexion(conexion)

    return resultado
