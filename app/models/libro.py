from app import db

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)  
    autor = db.Column(db.String(100), nullable=False)
    resumen = db.Column(db.Text, nullable=True)

    # NUEVO: Clave foránea. Si es NULL, el libro está disponible.
    socio_id = db.Column(db.Integer, db.ForeignKey('socios.id'), nullable=True)

    def esta_disponible(self):
        """Lógica equivalente a tu script original"""
        return self.socio_id is None

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "resumen": self.resumen,
            "disponible": self.esta_disponible(),
            "prestado_a": self.socio_prestado.nombre if self.socio_id else None
        }