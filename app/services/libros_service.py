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

def crear_libro(titulo, autor, genero, anio):
    nuevo_libro = Libro(
        titulo=titulo, 
        autor=autor, 
        genero=genero, 
        anio=anio       
    )
    db.session.add(nuevo_libro)
    db.session.commit()
    return nuevo_libro

def editar_libro(id, titulo, autor, genero, anio):
    libro = Libro.query.get_or_404(id)
    libro.titulo = titulo
    libro.autor = autor
    libro.genero = genero 
    libro.anio = anio     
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


def listar_socios_con_pendientes():
    # Join interno: Solo trae socios que aparecen en la tabla de libros
    return Socio.query.join(Libro).filter(Libro.socio_id == Socio.id).all()


def eliminar_libro_logica(id):
    libro = Libro.query.get_or_404(id)
    
    # REGLA R7: Si tiene socio asignado (no es None), NO se puede borrar
    if libro.socio_id is not None:
        return False, "No se puede borrar un libro que está prestado."
    
    db.session.delete(libro)
    db.session.commit()
    return True, "Libro eliminado correctamente."