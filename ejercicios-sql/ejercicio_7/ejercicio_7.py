from datetime import datetime
from sqlalchemy import create_engine, select, String, ForeignKey,CheckConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship
from typing import Optional
engine = create_engine("sqlite://", echo=False)

class Base(DeclarativeBase):
    pass


class Estudiante (Base):
    __tablename__ = "estudiante"
    id: Mapped[int] = mapped_column(primary_key=True)
    legajo: Mapped[int] 
    nombre: Mapped[str] = mapped_column(String(20))

    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates= "estudiante")


class Inscripcion (Base):
    __tablename__= "inscripcion"
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiante.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("curso.id"), primary_key=True)
    fecha_inscripcion: Mapped[datetime]
    calificacion_final: Mapped[Optional[float]] =mapped_column(CheckConstraint('calificacion_final >= 1 AND calificacion_final <= 10'))
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")


class Clase (Base):
    __tablename__ = "clase"
    id: Mapped[int] = mapped_column(primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("curso.id"))
    tema: Mapped[str] = mapped_column(String(20))
    duracion_minutos: Mapped[int]

    curso: Mapped["Curso"] = relationship(back_populates="clases")


class Curso(Base):
    __tablename__ = "curso"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(20))
    creditos: Mapped[int]
    id_profesor: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")
    clases: Mapped[list["Clase"]] = relationship(back_populates="curso")
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates= "curso")

class Departamento(Base):
    __tablename__ = "departamento"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(20))

    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")

class Profesor(Base):
    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    id_departamento: Mapped[int] = mapped_column(ForeignKey("departamento.id"))
    nombre: Mapped[str] = mapped_column(String(20))
    email: Mapped[str] = mapped_column(String(20))
    fecha_ingreso: Mapped[datetime]

    departamento: Mapped["Departamento"] = relationship(back_populates="profesores")
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")

Base.metadata.create_all(engine)

def main():
    with Session(engine) as session:
        depto1 = Departamento(nombre="depto1")
        depto2 = Departamento(nombre="depto2")

        profe1 = Profesor(nombre="luca", email="luca@gmail", fecha_ingreso=datetime.now())
        profe2 = Profesor(nombre="pepe", email="pepe@gmail", fecha_ingreso=datetime.now())
        profe3 = Profesor(nombre="juan", email="juan@gmail", fecha_ingreso=datetime.now())

        profe3.departamento = depto1
        profe1.departamento = depto1
        profe2.departamento = depto1

        curso_python = Curso(titulo="Python", creditos=5)
        curso_sql = Curso(titulo="SQL", creditos=4)
        
        profe1.cursos = [curso_python, curso_sql]

        clase1 = Clase(tema="basico", duracion_minutos=60)
        clase2 = Clase(tema="listas", duracion_minutos=90)
        
        curso_python.clases = [clase1, clase2]

        Estudiante1 = Estudiante(nombre="luca", legajo= 1000)
        Estudiante2 = Estudiante(nombre="pepe", legajo = 1001)

        inscripcion1 = Inscripcion(estudiante=Estudiante1, curso=curso_python,fecha_inscripcion= datetime.now(), calificacion_final=2.2)
        inscripcion2 = Inscripcion(estudiante=Estudiante2, curso=curso_python,fecha_inscripcion= datetime.now(), calificacion_final=9.9999)
        inscripcion3 = Inscripcion(estudiante=Estudiante1, curso=curso_sql,fecha_inscripcion= datetime.now(),calificacion_final=10)


        session.add_all([Estudiante1, Estudiante2, inscripcion1, inscripcion2, inscripcion3])
        session.commit()

        profeBD = session.scalars(select(Profesor)).all()
        
        for p in profeBD:
            print(f"profesor : {p.nombre}, departamento: {p.departamento.nombre}")
            print(f"Cursos dictados: {[c.titulo for c in p.cursos]}\n")

        print("otro sentido")
        #----------

        deptoBD = session.scalars(select(Departamento).where(Departamento.nombre == "depto1")).first()

        print(f"El {deptoBD.nombre} tiene estos profesores:")

        for profe in deptoBD.profesores:
            print(f"{profe.nombre} ({profe.email})")

        #----------

        cursoBD = session.scalars(select(Curso).where(Curso.titulo == "Python")).first()
        
        print(f"El curso '{cursoBD.titulo}' tiene este temario:")
        for clase in cursoBD.clases:
            print(f"{clase.tema} ({clase.duracion_minutos} min)")
        #----------
        for inscripcion in cursoBD.inscripciones:
            print(f"{inscripcion.estudiante.nombre} (Legajo: {inscripcion.estudiante.legajo} curso: {inscripcion.curso.titulo}, nota: {inscripcion.calificacion_final}, fecha de ingreso: {inscripcion.fecha_inscripcion})")
        #----------



if __name__ == "__main__":
    main()
