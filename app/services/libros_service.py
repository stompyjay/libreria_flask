from app import db
from app.models.libro import Libro
from app.models.socio import Socio

def listar_libros():
    return Libro.query.all()

def buscar_libros_por_titulo(titulo):
    if not titulo:
        return []
    return Libro.query.filter(Libro.titulo.ilike(f'%{titulo}%')).all()

def obtener_libro_por_id(id):
    return Libro.query.get_or_404(id)

def crear_libro(titulo, autor, resumen):
    nuevo_libro = Libro(titulo=titulo, autor=autor, resumen=resumen)
    db.session.add(nuevo_libro)
    db.session.commit()
    return nuevo_libro

def editar_libro(id, titulo, autor, resumen):
    libro = Libro.query.get_or_404(id)
    libro.titulo = titulo
    libro.autor = autor
    libro.resumen = resumen
    db.session.commit()
    return libro

def prestar_libro_logica(libro_id, socio_id):
    libro = Libro.query.get(libro_id)
    socio = Socio.query.get(socio_id)
    
    if not libro or not socio:
        return False, "Libro o socio no encontrados"
    
    if libro.socio_id is not None:
        return False, f"El libro '{libro.titulo}' ya está prestado."
        
    libro.socio_id = socio.id
    db.session.commit()
    return True, f"Libro prestado a {socio.nombre}"

def devolver_libro_logica(libro_id):
    libro = Libro.query.get_or_404(libro_id)
    if libro.socio_id:
        libro.socio_id = None
        db.session.commit()
        return True, f"El libro '{libro.titulo}' ha sido devuelto."
    return False, "Este libro no estaba prestado."

def listar_libros_disponibles():
    return Libro.query.filter_by(socio_id=None).all()

def listar_libros_prestados():
    # Devuelve libros que TIENEN socio (socio_id no es None)
    return Libro.query.filter(Libro.socio_id != None).all()