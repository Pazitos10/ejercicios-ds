from config import Base, engine
from typing import List, Optional
from datetime import datetime
from sqlalchemy import ForeignKey, String, DateTime, select, func
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship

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

def main():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        dit = Departamento(nombre="Sistemas")
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@u.edu", departamento=dit)
        
        curso_bdd = Curso(titulo="Bases de Datos", creditos=5, profesor=prof_1)
        curso_poo = Curso(titulo="Programación orientada a objetos", creditos=4, profesor=prof_1)
        
        laura = Estudiante(nombre="Laura Martinez", legajo="LEG-001")
        martin = Estudiante(nombre="Martin Gallegos", legajo="LEG-002")
        
        session.add_all([
            Inscripcion(estudiante=laura, curso=curso_bdd, calificacion_final=9.0),
            Inscripcion(estudiante=laura, curso=curso_poo, calificacion_final=10.0),
            Inscripcion(estudiante=martin, curso=curso_bdd, calificacion_final=7.5)
        ])
        session.commit()
    
    with Session(engine) as session:
        print("Cursos dictados por un profesor:")
        stmt = select(Curso).join(Curso.profesor).where(Profesor.nombre == "Facundo Cuell")
        
        cursos_profe = session.scalars(stmt).all()
        if cursos_profe:
            for c in cursos_profe:
                print(f" - {c.titulo}")
        else:
            print("No se encontraron cursos para ese profesor.")
            
        print("\nPromedio de calificaciones de un estudiante específico:")
        stmt = select(func.avg(Inscripcion.calificacion_final)).join(Inscripcion.estudiante).where(Estudiante.nombre == "Laura Martinez")
            
        promedio = session.scalars(stmt).first()
        print(f" - Promedio: {promedio}")

        print("\nCantidad de estudiantes inscriptos en cada curso:")
        stmt = select(Curso, func.count(Inscripcion.estudiante_id).label("cantidad_estudiantes")).join(Curso.inscripciones).group_by(Curso.id)
        
        resultados = session.execute(stmt).all()
        for curso, cantidad in resultados:
            print(f" - {curso.titulo}: {cantidad} estudiantes")
            
if __name__ == "__main__":
    main()




























from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, ForeignKey, DateTime, Float, select, func

from config import Base, engine

class Profesor(Base):
    __tablename__ = "profesores" 
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")

class Curso(Base):
    __tablename__ = "cursos"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="curso")

class Estudiante(Base):
    __tablename__ = "estudiantes"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="estudiante")

class Inscripcion(Base):
    __tablename__ = "inscripciones"
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiantes.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), primary_key=True)
    calificacion_final: Mapped[float] = mapped_column(Float, nullable=True)
    
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")

if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        prof_1 = Profesor(nombre="Facundo Cuell")
        curso_1 = Curso(titulo="Bases de Datos", profesor=prof_1)
        curso_2 = Curso(titulo="Programacion orientada a objetos", profesor=prof_1)
        est_1 = Estudiante(nombre="Laura Martinez")
        est_2 = Estudiante(nombre="Martin Gallegos")
        
        insc_1 = Inscripcion(estudiante=est_1, curso=curso_1, calificacion_final=9.0)
        insc_2 = Inscripcion(estudiante=est_1, curso=curso_2, calificacion_final=10.0)
        insc_3 = Inscripcion(estudiante=est_2, curso=curso_1, calificacion_final=7.5)
        
        sesion.add_all([prof_1, curso_1, curso_2, est_1, est_2, insc_1, insc_2, insc_3])
        sesion.commit()

    with Session(engine) as session:
        print("=== REPORTE 1: CURSOS DICTADOS POR UN PROFESOR ===")
        # Consigna: Listar todos los cursos que dicta un profesor específico usando join.
        # Usamos join() para cruzar la tabla Curso con la tabla Profesor filtrando por nombre.
        consulta_cursos = select(Curso).join(Curso.profesor).where(Profesor.nombre == "Facundo Cuell")
        
        print("Cursos de Facundo Cuell:")
        for curso in session.scalars(consulta_cursos):
            print(f" - {curso.titulo}")


        print("\n=== REPORTE 2: PROMEDIO DE UN ESTUDIANTE ===")
        # Consigna: Obtener el promedio de calificaciones de un estudiante en particular utilizando funciones de agregación (func.avg).
        # session.scalar() ejecuta la consulta y devuelve un único valor (el promedio numérico).
        consulta_promedio = select(func.avg(Inscripcion.calificacion_final)).join(Inscripcion.estudiante).where(Estudiante.nombre == "Laura Martinez")
        
        promedio_laura = session.scalar(consulta_promedio)
        print(f"Promedio de Laura Martinez: {promedio_laura}")


        print("\n=== REPORTE 3: CANTIDAD DE ALUMNOS POR CURSO ===")
        # Consigna: Contar cuántos estudiantes hay inscriptos en cada curso (func.count)[cite: 2].
        # Agrupamos por curso (group_by) y usamos execute() porque devolvemos dos columnas distintas (Título y Conteo).
        consulta_conteo = select(Curso.titulo, func.count(Inscripcion.estudiante_id)).join(Curso.inscripciones).group_by(Curso.id)
        
        print("Inscriptos por curso:")
        for titulo, cantidad in session.execute(consulta_conteo):
            print(f" - {titulo}: {cantidad} alumno/s")