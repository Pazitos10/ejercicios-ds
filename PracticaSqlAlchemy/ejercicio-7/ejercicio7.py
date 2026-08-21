from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, ForeignKey, DateTime, Float, select

from config import Base, engine

class Inscripcion(Base):
    __tablename__ = "inscripciones"
    
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiantes.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), primary_key=True)
    
    fecha_inscripcion: Mapped[datetime] = mapped_column(DateTime)
    calificacion_final: Mapped[float] = mapped_column(Float, nullable=True)
    
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")


class Estudiante(Base):
    __tablename__ = "estudiantes"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    legajo: Mapped[int] = mapped_column()
    
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="estudiante")


class Curso(Base):
    __tablename__ = "cursos"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="curso")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        est_1 = Estudiante(nombre="Facundo Cuell", legajo=5544)
        curso_1 = Curso(titulo="Bases de Datos")
        
        inscripcion= Inscripcion(estudiante=est_1, curso=curso_1, fecha_inscripcion=datetime.now(), calificacion_final=9.5)
        
        sesion.add_all([est_1, curso_1, inscripcion])
        sesion.commit()
                
    with Session(engine) as session:
        print("\nCALIFICACIONES")
        for insc in session.scalars(select(Inscripcion)):
            print(f"Alumno: {insc.estudiante.nombre}  Curso: {insc.curso.titulo}  Nota Final: {insc.calificacion_final}")