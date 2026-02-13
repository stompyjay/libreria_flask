from flask_wtf import FlaskForm
# OJO: He añadido IntegerField a los imports
from wtforms import StringField, TextAreaField, SubmitField, SelectField, IntegerField
# OJO: He añadido Optional y NumberRange a los imports
from wtforms.validators import DataRequired, Length, Optional, NumberRange

# 1. Formulario para Crear y Editar
class LibroForm(FlaskForm):
    titulo = StringField(
        "Título",
        validators=[DataRequired(message="El título es obligatorio"), Length(max=200)]
    )

    autor = StringField(
        "Autor",
        validators=[DataRequired(), Length(max=100)]
    )

    # --- NUEVOS CAMPOS (Que te faltaban) ---
    genero = StringField(
        "Género",
        validators=[Length(max=50)]
    )

    anio = IntegerField(
        "Año de publicación",
        validators=[Optional(), NumberRange(min=1000, max=2100)]
    )
    # ---------------------------------------

    submit = SubmitField("Guardar")

