import sys
from pathlib import Path

# Asegurar import del proyecto
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.config.mysqlconnection import connectToMySQL

DB = 'dbAlexander'

def fix_schema():
    mysql = connectToMySQL(DB)
    
    # Verificar columnas existentes
    print("Verificando estructura de la tabla peliculas...")
    columnas = mysql.query_db(
        """
        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_DEFAULT
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'peliculas'
        ORDER BY ORDINAL_POSITION;
        """,
        (DB,)
    )
    
    print("\nColumnas actuales:")
    for col in columnas:
        print(f"  - {col['COLUMN_NAME']} ({col['DATA_TYPE']}) - Nullable: {col['IS_NULLABLE']}, Default: {col['COLUMN_DEFAULT']}")
    
    # Verificar si existe la columna 'pelicula' antigua
    columnas_nombres = [col['COLUMN_NAME'] for col in columnas]
    
    if 'pelicula' in columnas_nombres:
        print("\n⚠️ Encontré la columna 'pelicula' antigua. La voy a eliminar...")
        mysql.query_db("ALTER TABLE peliculas DROP COLUMN pelicula;")
        print("✅ Columna 'pelicula' eliminada.")
    
    # Eliminar columnas duplicadas
    if 'estreno' in columnas_nombres:
        print("\n⚠️ Encontré la columna 'estreno' duplicada. La voy a eliminar...")
        mysql.query_db("ALTER TABLE peliculas DROP COLUMN estreno;")
        print("✅ Columna 'estreno' eliminada.")
    
    if 'autor_id' in columnas_nombres:
        print("\n⚠️ Encontré la columna 'autor_id' duplicada. La voy a eliminar...")
        mysql.query_db("ALTER TABLE peliculas DROP COLUMN autor_id;")
        print("✅ Columna 'autor_id' eliminada.")
    
    # Verificar que existan las columnas necesarias
    columnas_requeridas = ['titulo', 'director', 'fecha_estreno', 'sinopsis', 'usuario_id']
    for col in columnas_requeridas:
        if col not in columnas_nombres:
            print(f"⚠️ Falta la columna '{col}'. Ejecuta scripts/init_db.py para agregarla.")
    
    print("\n✅ Verificación completada.")

if __name__ == "__main__":
    fix_schema()
