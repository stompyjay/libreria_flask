from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from app.forms.login_form import LoginForm
# Importamos el servicio nuevo en vez del Modelo
from app.services.auth_service import obtener_usuario_por_username

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        # Usamos el servicio
        user = obtener_usuario_por_username(form.username.data)
        
        if user and user.password == form.password.data:
            login_user(user)
            return redirect(url_for('libros.listar'))
            
        flash('Usuario o contraseña incorrectos', 'danger')
        
    return render_template('paginas/auth/login.html', form=form)

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada correctamente', 'success')
    return redirect(url_for('auth.login'))