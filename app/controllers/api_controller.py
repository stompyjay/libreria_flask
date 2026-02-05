from flask import Blueprint, jsonify
# NO importamos Modelos ni db
from app.services.libros_service import (
    listar_libros, 
    listar_libros_disponibles, 
    buscar_libros_por_titulo, 
    listar_libros_prestados
)
from app.services.socios_service import obtener_socio_por_id

api_bp = Blueprint('api', __name__, url_prefix='/api')

# 1. Muestra todos los libros
@api_bp.route('/libros', methods=['GET'])
def api_libros():
    libros = listar_libros() # Usamos servicio
    data = []
    for l in libros:
        data.append({
            'id': l.id, 
            'titulo': l.titulo, 
            'autor': l.autor, 
            'estado': 'Prestado' if l.socio_id else 'Disponible'
        })
    return jsonify(data)

# 2. Muestra sólo los libros disponibles
@api_bp.route('/libros/disponibles', methods=['GET'])
def api_libros_disponibles():
    libros = listar_libros_disponibles() # Usamos servicio nuevo
    data = [{'id': l.id, 'titulo': l.titulo, 'autor': l.autor} for l in libros]
    return jsonify(data)

# 3. Buscar libros por título
@api_bp.route('/libros/buscar/<titulo>', methods=['GET'])
def api_buscar(titulo):
    libros = buscar_libros_por_titulo(titulo) # Usamos servicio existente
    data = [{'id': l.id, 'titulo': l.titulo, 'autor': l.autor} for l in libros]
    return jsonify(data)

# 4. Listado de socios que tienen un libro prestado
@api_bp.route('/libros/socios/prestamos', methods=['GET'])
def api_socios_prestamos():
    libros_prestados = listar_libros_prestados() # Usamos servicio nuevo
    
    data = []
    for libro in libros_prestados:
        # Al usar SQLAlchemy, libro.socio ya carga el objeto Socio automáticamente
        # No hace falta llamar al servicio de socios aquí si la relación está bien hecha en el Modelo.
        if libro.socio:
            data.append({
                'nombre_socio': libro.socio.nombre,
                'email_socio': libro.socio.email,
                'libro_prestado': libro.titulo
            })
            
    return jsonify(data)