from functools import wraps
from flask import flash, redirect, url_for
from app.models.libro import Libro

def verificar_disponibilidad(f):
    @wraps(f)
    def decorated_function(libro_id, *args, **kwargs):
        # Buscamos el libro antes de ejecutar la función original
        libro = Libro.query.get(libro_id)
        
        if not libro:
            flash("El libro no existe.", "danger")
            return redirect(url_for('libros.listar'))

        if libro.socio_id is not None:
            flash(f"ERROR: El libro '{libro.titulo}' ya está prestado. Operación cancelada.", "danger")
            return redirect(url_for('libros.detalle', id=libro_id))
        
        # Si todo está bien, ejecutamos la función original
        return f(libro_id, *args, **kwargs)
    return decorated_function