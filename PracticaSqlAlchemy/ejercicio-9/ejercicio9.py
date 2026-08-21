from config import Base, engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import ForeignKey, String, DateTime, select, func
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from typing import List, Optional
from datetime import datetime

class Departamento(Base):
    __tablename__ = "departamentos"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    profesores: Mapped[List["Profesor"]] = relationship(back_populates="departamento")
    
class Profesor(Base):
    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    departamento_id: Mapped[int] = mapped_column(ForeignKey("departamentos.id"))
    departamento: Mapped["Departamento"] = relationship(back_populates="profesores")
    cursos: Mapped[List["Curso"]] = relationship(back_populates="profesor")
    
class Curso(Base):
    __tablename__ = "cursos"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    creditos: Mapped[int] = mapped_column()
    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")
    clases: Mapped[List["Clase"]] = relationship(back_populates="curso")
    inscripciones: Mapped[List["Inscripcion"]] = relationship(back_populates="curso")
    
class Clase(Base):
    __tablename__ = "clases"
    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(100))
    duracion_minutos: Mapped[int] = mapped_column()
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"))
    curso: Mapped["Curso"] = relationship(back_populates="clases")
    
class Estudiante(Base):
    __tablename__ = "estudiantes"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    legajo: Mapped[str] = mapped_column(String(20))
    inscripciones: Mapped[List["Inscripcion"]] = relationship(back_populates="estudiante")

class Inscripcion(Base):
    __tablename__ = "inscripciones"
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiantes.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), primary_key=True)
    fecha_inscripcion: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    calificacion_final: Mapped[Optional[float]] = mapped_column()
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")



def matricular_alumno(session, estudiante, curso, nota):
    print(f"Intentando matricular a {estudiante.nombre} en '{curso.titulo}'...")
    
    try:
        nueva_inscripcion = Inscripcion(estudiante=estudiante, curso=curso, calificacion_final=nota)
        session.add(nueva_inscripcion)
        
        session.commit() 
        print("Transacción completada\n")
        
    except SQLAlchemyError as error:
        session.rollback() 
        print("Error de integridad")


def main():
    with Session(engine) as session:
        estudiante_bdd = session.scalars(select(Estudiante).where(Estudiante.nombre == "Laura Martinez")).first()
        curso_bdd = session.scalars(select(Curso).where(Curso.titulo == "Bases de Datos")).first()
        
        if estudiante_bdd and curso_bdd:
            print("Provocando error de integridad")
            matricular_alumno(session, estudiante_bdd, curso_bdd, nota=8.0)
        else:
            print("No se encontró el alumno o el curso en la base de datos.")
        
if __name__ == "__main__":
    main()