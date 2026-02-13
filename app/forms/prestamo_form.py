from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField
from wtforms.validators import DataRequired

class PrestamoForm(FlaskForm):
    socio_id = SelectField(
        "Seleccionar Socio", 
        coerce=int, 
        validators=[DataRequired(message="Debes seleccionar un socio")]
    )
    submit = SubmitField("Confirmar Acción")