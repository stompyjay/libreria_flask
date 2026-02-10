from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Length

# 1. Formulario para Crear y Editar (El que ya tenías)
class LibroForm(FlaskForm):
    titulo = StringField(
        "Título",
        validators=[DataRequired(message="El título es obligatorio"), Length(max=200)]
    )

    autor = StringField(
        "Autor",
        validators=[DataRequired(), Length(max=100)]
    )

    resumen = TextAreaField(
        "Resumen",
       # validators=[Length(min=5, max=1000)]
    )

    submit = SubmitField("Guardar")

# 2. Formulario para PRESTAR (Nuevo - Obligatorio según rúbrica)
class PrestamoForm(FlaskForm):
    # SelectField crea un menú desplegable (<select>)
    # coerce=int es vital: convierte el valor "1" (string del HTML) a 1 (entero para la BD)
    socio_id = SelectField(
        "Seleccionar Socio", 
        coerce=int, 
        validators=[DataRequired(message="Debes seleccionar un socio")]
    )
    
    submit = SubmitField("Confirmar Préstamo")

# 3. Formulario para BUSCAR (Nuevo - Obligatorio según rúbrica)
class BusquedaForm(FlaskForm):
    palabra_clave = StringField(
        "Buscar libro",
        validators=[DataRequired()]
    )
    
    submit = SubmitField("Buscar")