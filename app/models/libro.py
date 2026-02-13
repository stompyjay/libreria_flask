from app import db

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)    
    autor = db.Column(db.String(100), nullable=False)
    
    # NUEVOS CAMPOS
    genero = db.Column(db.String(50), nullable=True)
    anio = db.Column(db.Integer, nullable=True)

    # Relación con Socio (se mantiene igual)
    socio_id = db.Column(db.Integer, db.ForeignKey('socios.id'), nullable=True)
    socio = db.relationship("Socio", back_populates="libros")

    def esta_disponible(self):
        return self.socio_id is None

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            # AÑADIR ESTOS DOS:
            "genero": self.genero,
            "anio": self.anio,
            # -----------------
            "estado": "Disponible" if self.esta_disponible() else "Prestado",
            "prestado_a": self.socio.nombre if self.socio else None
        }