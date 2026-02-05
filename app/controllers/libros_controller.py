from flask import Blueprint, request, render_template, redirect, url_for, flash
from app.forms.libro_form import LibroForm, PrestamoForm
# NO IMPORTAMOS MODELOS NI DB
from app.services.libros_service import (
    listar_libros, buscar_libros_por_titulo, obtener_libro_por_id,
    crear_libro, editar_libro, prestar_libro_logica, devolver_libro_logica
)
from app.services.socios_service import listar_socios
from app.decorators.auth_decorator import role_required

libros_bp = Blueprint("libros", __name__, url_prefix="/libros")

@libros_bp.route("/")
def listar():
    busqueda = request.args.get('q')
    if busqueda:
        libros = buscar_libros_por_titulo(busqueda)
    else:
        libros = listar_libros()
    return render_template("paginas/libros/libros.html", libros=libros)

@libros_bp.route("/grid")
def grid():
    libros = listar_libros()
    return render_template("paginas/libros/librosGrid.html", libros=libros)

@libros_bp.route("/<int:id>", methods=["GET","POST"])
def detalle(id):
    libro = obtener_libro_por_id(id)
    socios = listar_socios() 
    
    form_editar = LibroForm(obj=libro)
    form_prestar = PrestamoForm()
    form_prestar.socio_id.choices = [(s.id, f"{s.nombre} ({s.email})") for s in socios]

    if request.method == "POST":
        if "submit" in request.form and form_editar.validate_on_submit():
            editar_libro(id, form_editar.titulo.data, form_editar.autor.data, form_editar.resumen.data)
            flash("Libro actualizado correctamente", "success")
            return redirect(url_for("libros.detalle", id=id))

    return render_template("paginas/libros/libro_editar.html", 
                           form=form_editar, 
                           form_prestar=form_prestar, 
                           libro=libro)

@libros_bp.route("/crear", methods=["GET", "POST"])
@role_required('admin')
def crear():
    form = LibroForm()
    if form.validate_on_submit():
        crear_libro(form.titulo.data, form.autor.data, form.resumen.data)
        flash("Libro creado con éxito", "success")
        return redirect(url_for("libros.listar"))
    return render_template("paginas/libros/libro_crear.html", form=form)

@libros_bp.route("/prestar/<int:libro_id>", methods=["POST"])
@role_required('admin')
def prestar(libro_id):
    form = PrestamoForm()
    # Necesitamos volver a cargar choices para validar, aunque sea POST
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
        
    return redirect(url_for("libros.detalle", id=libro_id))

@libros_bp.route("/devolver/<int:libro_id>", methods=["POST"])
def devolver(libro_id):
    exito, mensaje = devolver_libro_logica(libro_id)
    if exito:
        flash(mensaje, "success")
    else:
        flash(mensaje, "warning")
    return redirect(url_for("libros.detalle", id=libro_id))