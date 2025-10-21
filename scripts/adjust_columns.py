import sys
from pathlib import Path

# Asegurar import del proyecto
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.config.mysqlconnection import connectToMySQL

DB = 'dbAlexander'

def adjust_columns():
    mysql = connectToMySQL(DB)
    
    print("Ajustando columnas para permitir valores NULL donde sea necesario...")
    
    # Hacer que director, sinopsis y fecha_estreno sean nullable
    mysql.query_db("ALTER TABLE peliculas MODIFY COLUMN director VARCHAR(255) NULL;")
    print("✅ Columna 'director' ahora permite NULL")
    
    mysql.query_db("ALTER TABLE peliculas MODIFY COLUMN sinopsis TEXT NULL;")
    print("✅ Columna 'sinopsis' ahora permite NULL")
    
    mysql.query_db("ALTER TABLE peliculas MODIFY COLUMN fecha_estreno DATE NULL;")
    print("✅ Columna 'fecha_estreno' ahora permite NULL")
    
    print("\n✅ Ajustes completados.")

if __name__ == "__main__":
    adjust_columns()
