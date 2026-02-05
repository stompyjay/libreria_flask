from app.models.usuario import Usuario

def obtener_usuario_por_username(username):
    return Usuario.query.filter_by(username=username).first()