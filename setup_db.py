"""Script para crear tablas y cargar datos"""
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def ejecutar_sql_file(filename):
    """Ejecuta un archivo SQL"""
    conn = psycopg2.connect(
        database=os.getenv('DB_NAME', 'copacabana'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', '12345678'),
        host=os.getenv('DB_HOST', 'localhost'),
        port=os.getenv('DB_PORT', '5432')
    )

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            sql = f.read()

        cursor = conn.cursor()
        cursor.execute(sql)
        conn.commit()
        print(f"Ejecutado: {filename}")
        cursor.close()
        return True
    except Exception as e:
        print(f"Error ejecutando {filename}: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

if __name__ == "__main__":
    print("Creando tablas...")
    if ejecutar_sql_file("sql/create_tables.sql"):
        print("Tablas creadas exitosamente!")
    else:
        print("Error al crear tablas")
