import sys
from pathlib import Path

# Asegurar import del proyecto
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.config.mysqlconnection import connectToMySQL

DB = 'dbAlexander'

def check_comments():
    mysql = connectToMySQL(DB)
    
    print("Verificando estructura de la tabla comentarios...")
    columnas = mysql.query_db(
        """
        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_DEFAULT
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'comentarios'
        ORDER BY ORDINAL_POSITION;
        """,
        (DB,)
    )
    
    if columnas:
        print("\nColumnas actuales en la tabla comentarios:")
        for col in columnas:
            print(f"  - {col['COLUMN_NAME']} ({col['DATA_TYPE']}) - Nullable: {col['IS_NULLABLE']}, Default: {col['COLUMN_DEFAULT']}")
    else:
        print("\n⚠️ La tabla comentarios no existe o está vacía.")

if __name__ == "__main__":
    check_comments()
