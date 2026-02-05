from flask_login import UserMixin
from app import db

class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False) # En producción usaríamos hash
    role = db.Column(db.String(20), default="user") # 'admin' o 'user'