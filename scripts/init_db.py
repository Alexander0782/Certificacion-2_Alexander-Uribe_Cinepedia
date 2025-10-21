import os
import sys
from pathlib import Path

# Asegurar que el directorio raíz del proyecto esté en sys.path
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.config.mysqlconnection import connectToMySQL

DB = 'dbAlexander'

def create_tables():
    mysql = connectToMySQL(DB)

    # Crear tabla usuarios
    mysql.query_db(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            activo BOOLEAN DEFAULT TRUE,
            creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
            actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    )

    # Crear tabla peliculas (si no existe con esquema antiguo)
    mysql.query_db(
        """
        CREATE TABLE IF NOT EXISTS peliculas (
            id INT AUTO_INCREMENT PRIMARY KEY,
            titulo VARCHAR(255) NOT NULL,
            creado_en DATETIME DEFAULT CURRENT_TIMESTAMP,
            actualizado_en DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    )

    # Asegurar columnas nuevas en peliculas
    def column_exists(table, column):
        res = mysql.query_db(
            """
            SELECT COUNT(*) AS c FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = %(db)s AND TABLE_NAME = %(table)s AND COLUMN_NAME = %(column)s;
            """,
            {"db": DB, "table": table, "column": column}
        )
        return res and res[0]['c'] > 0

    # Asegurar columna titulo
    if not column_exists('peliculas', 'titulo'):
        mysql.query_db("ALTER TABLE peliculas ADD COLUMN titulo VARCHAR(255) NOT NULL DEFAULT '' AFTER id;")

    # Nuevos campos: director, fecha_estreno, sinopsis, usuario_id
    if not column_exists('peliculas', 'director'):
        mysql.query_db("ALTER TABLE peliculas ADD COLUMN director VARCHAR(255) NULL AFTER titulo;")
    if not column_exists('peliculas', 'fecha_estreno'):
        mysql.query_db("ALTER TABLE peliculas ADD COLUMN fecha_estreno DATE NULL AFTER director;")
    if not column_exists('peliculas', 'sinopsis'):
        mysql.query_db("ALTER TABLE peliculas ADD COLUMN sinopsis TEXT NULL AFTER fecha_estreno;")
    if not column_exists('peliculas', 'usuario_id'):
        mysql.query_db("ALTER TABLE peliculas ADD COLUMN usuario_id INT NULL AFTER sinopsis;")
        mysql.query_db(
            "ALTER TABLE peliculas ADD CONSTRAINT fk_peliculas_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE SET NULL;"
        )

    # Crear tabla comentarios
    mysql.query_db(
        """
        CREATE TABLE IF NOT EXISTS comentarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            contenido TEXT NOT NULL,
            pelicula_id INT NOT NULL,
            usuario_id INT NOT NULL,
            fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (pelicula_id) REFERENCES peliculas(id) ON DELETE CASCADE,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    )

    print("Tablas verificadas/creadas en la base de datos", DB)

if __name__ == "__main__":
    create_tables()
