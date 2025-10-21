import sys
from pathlib import Path

# Asegurar import del proyecto
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from base.models.pelicula_model import Pelicula

peliculas = Pelicula.obtener_todas()
print(f"Total peliculas: {len(peliculas)}")
for p in peliculas:
    print(f"- #{p.id} | {p.titulo} | {p.director} | {p.fecha_estreno} | {p.usuario_id}")
