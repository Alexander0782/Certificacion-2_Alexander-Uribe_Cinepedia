import sys
from pathlib import Path

# Asegurar import del proyecto
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.config.mysqlconnection import connectToMySQL

DB = 'dbAlexander'

def clean_schema():
    mysql = connectToMySQL(DB)
    
    print("Eliminando restricciones de clave foránea duplicadas...")
    
    # Obtener todas las restricciones de la tabla peliculas
    constraints = mysql.query_db(
        """
        SELECT CONSTRAINT_NAME
        FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'peliculas' AND REFERENCED_TABLE_NAME IS NOT NULL;
        """,
        (DB,)
    )
    
    print(f"Restricciones encontradas: {[c['CONSTRAINT_NAME'] for c in constraints]}")
    
    # Eliminar restricciones con autor_id
    for constraint in constraints:
        constraint_name = constraint['CONSTRAINT_NAME']
        if 'autor' in constraint_name.lower() or constraint_name == 'fk_peliculas_usuarios':
            print(f"Eliminando restricción: {constraint_name}")
            try:
                mysql.query_db(f"ALTER TABLE peliculas DROP FOREIGN KEY {constraint_name};")
                print(f"✅ Restricción {constraint_name} eliminada.")
            except Exception as e:
                print(f"⚠️ Error al eliminar {constraint_name}: {e}")
    
    # Ahora eliminar la columna autor_id
    print("\nEliminando columna autor_id...")
    try:
        mysql.query_db("ALTER TABLE peliculas DROP COLUMN autor_id;")
        print("✅ Columna autor_id eliminada.")
    except Exception as e:
        print(f"⚠️ Error al eliminar autor_id: {e}")
    
    print("\n✅ Limpieza completada.")

if __name__ == "__main__":
    clean_schema()
