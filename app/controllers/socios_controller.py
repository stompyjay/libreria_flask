from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.forms.socio_form import SocioForm
from app.services.socios_service import listar_socios_con_pendientes # <--- IMPORTAR ESTO
# Importamos SOLO los servicios
from app.services.socios_service import (
    listar_socios, buscar_socios, crear_socio, 
    obtener_socio_por_id, actualizar_socio, eliminar_socio_logica
)

socios_bp = Blueprint("socios", __name__, url_prefix="/socios")

@socios_bp.route("/")
def listar():
    busqueda = request.args.get('q')
    if busqueda:
        socios = buscar_socios(busqueda)
    else:
        socios = listar_socios()
    return render_template("paginas/socios/socios.html", socios=socios)

@socios_bp.route("/crear", methods=["GET", "POST"])
def crear():
    form = SocioForm()
    if form.validate_on_submit():
        crear_socio(form.nombre.data, form.email.data)
        return redirect(url_for("socios.listar"))
    return render_template("paginas/socios/socio_crear.html", form=form)

@socios_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    socio = obtener_socio_por_id(id) # Pedimos el objeto al servicio
    form = SocioForm(obj=socio)
    
    if form.validate_on_submit():
        actualizar_socio(id, form)
        flash("Socio actualizado correctamente", "success")
        return redirect(url_for('socios.listar'))
        
    return render_template("paginas/socios/socio_editar.html", form=form, socio=socio)

@socios_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    # Toda la lógica compleja se fue al servicio
    exito, mensaje = eliminar_socio_logica(id)
    
    if exito:
        flash(mensaje, "success")
    else:
        flash(mensaje, "danger")
        
    return redirect(url_for('socios.listar'))

@socios_bp.route("/con-prestamos")
def listado_prestamos():
    socios = listar_socios_con_pendientes()
    return render_template("paginas/socios/socios_prestamos.html", socios=socios)