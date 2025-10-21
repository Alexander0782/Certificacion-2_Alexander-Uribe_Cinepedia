# Modelo de Película
# Encapsula toda la lógica relacionada con las películas en la base de datos
from base.config.mysqlconnection import connectToMySQL
from flask import flash
from datetime import datetime

class Pelicula:
    """Clase que representa una película y maneja la lógica relacionada con las películas en la base de datos."""
    db = 'dbAlexander'  # Nombre de la base de datos

    def __init__(self, data):
        """Constructor: inicializa los atributos de la película a partir de un diccionario de datos."""
        self.id = data['id']
        self.titulo = data['titulo']
        self.director = data.get('director')
        self.fecha_estreno = data.get('fecha_estreno')
        self.sinopsis = data.get('sinopsis')
        self.usuario_id = data.get('usuario_id')
        self.creado_en = data.get('creado_en')
        self.actualizado_en = data.get('actualizado_en')

    @classmethod
    def guardar_pelicula(cls, data):
        """Guarda una nueva película en la base de datos."""
        query = """
            INSERT INTO peliculas (titulo, director, fecha_estreno, sinopsis, usuario_id)
            VALUES (%(titulo)s, %(director)s, %(fecha_estreno)s, %(sinopsis)s, %(usuario_id)s);
        """
        resultado = connectToMySQL(cls.db).query_db(query, data)
        return resultado
    
    @classmethod
    def obtener_todas(cls):
        """Obtiene todas las películas de la base de datos."""
        query = "SELECT * FROM peliculas;"
        resultados = connectToMySQL(cls.db).query_db(query)
        peliculas = []
        for fila in resultados:
            peliculas.append(cls(fila))
        return peliculas
    
    @classmethod
    def editar_pelicula(cls, data):
        """Edita una película existente en la base de datos."""
        query = """
            UPDATE peliculas
            SET titulo = %(titulo)s, director = %(director)s, fecha_estreno = %(fecha_estreno)s, sinopsis = %(sinopsis)s
            WHERE id = %(id)s;
        """
        connectToMySQL(cls.db).query_db(query, data)
        return data['id']
    
    @classmethod
    def eliminar_pelicula(cls, data):
        """Elimina una película de la base de datos."""
        query = "DELETE FROM peliculas WHERE id = %(id)s;"
        connectToMySQL(cls.db).query_db(query, data)
        return data['id']
    
    @classmethod
    def obtener_por_id(cls, data):
        """Obtiene una película de la base de datos por su ID."""
        query = "SELECT * FROM peliculas WHERE id = %(id)s;"
        resultado = connectToMySQL(cls.db).query_db(query, data)
        if not resultado:
            return None
        return cls(resultado[0])
    
    @classmethod
    def buscar_por_titulo(cls, titulo):
        """Busca películas por título."""
        query = "SELECT * FROM peliculas WHERE titulo LIKE %(titulo)s;"
        data = {'titulo': f'%{titulo}%'}
        resultados = connectToMySQL(cls.db).query_db(query, data)
        peliculas = []
        for fila in resultados:
            peliculas.append(cls(fila))
        return peliculas
    
    @classmethod
    def existe_titulo(cls, titulo, excluir_id=None):
        """Verifica si ya existe una película con el mismo título (exacto, sin distinguir mayúsculas)."""
        if excluir_id:
            query = "SELECT COUNT(*) as count FROM peliculas WHERE LOWER(titulo) = LOWER(%(titulo)s) AND id != %(excluir_id)s;"
            data = {'titulo': titulo, 'excluir_id': excluir_id}
        else:
            query = "SELECT COUNT(*) as count FROM peliculas WHERE LOWER(titulo) = LOWER(%(titulo)s);"
            data = {'titulo': titulo}
        resultado = connectToMySQL(cls.db).query_db(query, data)
        return resultado[0]['count'] > 0 if resultado else False
    
    @staticmethod
    def validar_pelicula(data):
        """Valida los datos de una película antes de guardarla o editarla."""
        es_valido = True
        if len(data.get('titulo', '')) < 2:
            es_valido = False
            flash("El título debe tener al menos 2 caracteres.", "error_pelicula")
        if len(data.get('director', '')) < 3:
            es_valido = False
            flash("El director debe tener al menos 3 caracteres.", "error_pelicula")
        if len(data.get('sinopsis', '')) < 10:
            es_valido = False
            flash("La sinopsis debe tener al menos 10 caracteres.", "error_pelicula")
        fecha_texto = data.get('fecha_estreno')
        try:
            if not fecha_texto:
                raise ValueError('fecha requerida')
            # Validar formato de fecha (YYYY-MM-DD)
            datetime.strptime(fecha_texto, '%Y-%m-%d')
        except Exception:
            es_valido = False
            flash("La fecha de estreno debe tener formato válido YYYY-MM-DD.", "error_pelicula")
        return es_valido
    