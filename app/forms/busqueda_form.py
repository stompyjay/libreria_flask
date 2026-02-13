from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

class BusquedaForm(FlaskForm):
    palabra_clave = StringField(
        "Buscar",
        validators=[DataRequired()],
        render_kw={"placeholder": "Buscar por título..."}
    )
    submit = SubmitField("Buscar")