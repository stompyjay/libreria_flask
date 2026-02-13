from app import db

class Socio(db.Model):
    __tablename__ = "socios"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    
    # RELACIÓN BIDIRECCIONAL
    libros = db.relationship('Libro', back_populates='socio', lazy=True)