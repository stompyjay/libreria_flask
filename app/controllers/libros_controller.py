from flask import Blueprint, request, render_template, redirect, url_for, flash

# --- AQUÍ ESTÁ EL CAMBIO ---
# Importamos cada formulario desde su propio archivo
from app.forms.libro_form import LibroForm
from app.forms.prestamo_form import PrestamoForm
# ---------------------------

from app.decorators.custom_decorators import verificar_disponibilidad
from app.services.libros_service import (
    listar_libros, buscar_libros_por_titulo, obtener_libro_por_id,
    crear_libro, editar_libro, prestar_libro_logica, devolver_libro_logica, listar_libros_disponibles,
    eliminar_libro_logica
)
from app.services.socios_service import listar_socios
from app.decorators.auth_decorator import role_required

libros_bp = Blueprint("libros", __name__, url_prefix="/libros")

# 1. LISTADO (Ahora pasamos un form vacío para el botón de borrar)
@libros_bp.route("/")
def listar():
    busqueda = request.args.get('q')
    if busqueda:
        libros = buscar_libros_por_titulo(busqueda)
        titulo = f"Resultados para: {busqueda}"
    else:
        libros = listar_libros()
        titulo = None

    # Creamos un formulario vacío SOLO para generar el token CSRF 
    # necesario para los botones de eliminar en la tabla
    form = LibroForm()

    return render_template("paginas/libros/libros.html", 
                           libros=libros, 
                           titulo=titulo, 
                           form=form)

@libros_bp.route("/grid")
def grid():
    libros = listar_libros()
    return render_template("paginas/libros/librosGrid.html", libros=libros)

# 2. EDITAR (Solo datos del libro, nada de préstamos)
@libros_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    libro = obtener_libro_por_id(id)
    form = LibroForm(obj=libro)

    if form.validate_on_submit():
        editar_libro(id, form.titulo.data, form.autor.data, form.genero.data, form.anio.data)
        flash("Libro actualizado correctamente", "success")
        return redirect(url_for("libros.listar"))

    return render_template("paginas/libros/libro_editar.html", form=form, libro=libro)

# 3. GESTIONAR (Nueva ruta exclusiva para Préstamos/Devoluciones)
@libros_bp.route("/gestionar/<int:id>")
def gestionar(id):
    libro = obtener_libro_por_id(id)
    
    # Preparamos el formulario de préstamo
    form_prestar = PrestamoForm()
    socios = listar_socios()
    form_prestar.socio_id.choices = [(s.id, f"{s.nombre} ({s.email})") for s in socios]

    return render_template("paginas/libros/libro_gestionar.html", 
                           libro=libro, 
                           form_prestar=form_prestar)

@libros_bp.route("/crear", methods=["GET", "POST"])
@role_required('admin')
def crear():
    form = LibroForm()
    if form.validate_on_submit():
        crear_libro(form.titulo.data, form.autor.data, form.genero.data, form.anio.data)
        flash("Libro creado con éxito", "success")
        return redirect(url_for("libros.listar"))
    return render_template("paginas/libros/libro_crear.html", form=form)

# 4. ACCIÓN PRESTAR (Redirige a gestionar)
@libros_bp.route("/prestar/<int:libro_id>", methods=["POST"])
@role_required('admin')
@verificar_disponibilidad
def prestar(libro_id):
    form = PrestamoForm()
    socios = listar_socios()
    form.socio_id.choices = [(s.id, f"{s.nombre} ({s.email})") for s in socios]
    
    if form.validate_on_submit():
        exito, mensaje = prestar_libro_logica(libro_id, form.socio_id.data)
        if exito:
            flash(mensaje, "success")
        else:
            flash(mensaje, "danger")
    else:
        flash("Error: Seleccione un socio válido.", "danger")
        
    # Redirigimos de vuelta a la pantalla de gestión del libro
    return redirect(url_for("libros.gestionar", id=libro_id))

# 5. ACCIÓN DEVOLVER (Redirige a gestionar)
@libros_bp.route("/devolver/<int:libro_id>", methods=["POST"])
def devolver(libro_id):
    exito, mensaje = devolver_libro_logica(libro_id)
    if exito:
        flash(mensaje, "success")
    else:
        flash(mensaje, "warning")
    
    # Redirigimos de vuelta a la pantalla de gestión del libro
    return redirect(url_for("libros.gestionar", id=libro_id))


@libros_bp.route("/disponibles")
def disponibles():
    libros = listar_libros_disponibles()
    # Necesitamos pasar el form vacío aquí también por si reutilizas la tabla con botón borrar
    form = LibroForm()
    return render_template("paginas/libros/libros.html", libros=libros, titulo="Libros Disponibles", form=form)


@libros_bp.route("/eliminar/<int:id>", methods=["POST"])
@role_required('admin')
def eliminar(id):
    exito, mensaje = eliminar_libro_logica(id)
    
    if exito:
        flash(mensaje, "success")
        return redirect(url_for("libros.listar"))
    else:
        flash(mensaje, "danger")
        # Si falla (ej. estaba prestado), volvemos al listado
        return redirect(url_for("libros.listar"))