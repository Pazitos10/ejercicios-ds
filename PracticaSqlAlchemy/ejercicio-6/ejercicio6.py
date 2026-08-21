from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, ForeignKey, Table, Column

from config import Base, engine

tabla_inscripcion = Table("inscripcion_basica", Base.metadata, Column("estudiante_id", ForeignKey("estudiantes.id"), primary_key=True),
    Column("curso_id", ForeignKey("cursos.id"), primary_key=True)
)

class Estudiante(Base):
    __tablename__ = "estudiantes"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    legajo: Mapped[int] = mapped_column()
    
    cursos: Mapped[list["Curso"]] = relationship(secondary=tabla_inscripcion, back_populates="estudiantes")


class Curso(Base):
    __tablename__ = "cursos"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    
    estudiantes: Mapped[list["Estudiante"]] = relationship(secondary=tabla_inscripcion, back_populates="cursos")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        est_1 = Estudiante(nombre="Facundo Cuell", legajo=5544)
        est_2 = Estudiante(nombre="Laura Martinez", legajo=5545)
        
        curso_1 = Curso(titulo="Bases de Datos")
        curso_2 = Curso(titulo="Programación orientada a objetos")
        
        est_1.cursos = [curso_1, curso_2]
        est_2.cursos = [curso_1]
        
        sesion.add_all([est_1, est_2, curso_1, curso_2])
        sesion.commit()
        