from app import db
from app.models.socio import Socio
from app.models.libro import Libro
from sqlalchemy import or_

def listar_socios():
    return Socio.query.all()

def buscar_socios(termino):
    # Lógica de búsqueda que estaba en el controlador
    if not termino:
        return []
    return Socio.query.filter(
        or_(
            Socio.nombre.ilike(f'%{termino}%'),
            Socio.email.ilike(f'%{termino}%')
        )
    ).all()

def obtener_socio_por_id(id):
    return Socio.query.get_or_404(id)

def crear_socio(nombre, email):
    nuevo_socio = Socio(nombre=nombre, email=email)
    db.session.add(nuevo_socio)
    db.session.commit()
    return nuevo_socio

def actualizar_socio(socio_id, form_data):
    # form_data es el formulario ya validado
    socio = Socio.query.get_or_404(socio_id)
    form_data.populate_obj(socio)
    db.session.commit()
    return socio

def eliminar_socio_logica(id):
    socio = Socio.query.get_or_404(id)
    
    # Verificamos préstamos pendientes
    prestamos_pendientes = Libro.query.filter_by(socio_id=socio.id).first()
    
    if prestamos_pendientes:
        return False, f"Error: No se puede borrar a {socio.nombre} porque tiene libros prestados."
    
    db.session.delete(socio)
    db.session.commit()
    return True, "Socio eliminado correctamente"


def listar_socios_con_pendientes():
    # Realiza un JOIN entre Socio y Libro para obtener solo los que tienen libros asignados
    return Socio.query.join(Libro).filter(Libro.socio_id == Socio.id).all()