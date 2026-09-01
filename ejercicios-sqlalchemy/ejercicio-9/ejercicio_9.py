from datetime import datetime
from sqlalchemy import String, DateTime, create_engine, select, ForeignKey 
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship 

#Base de modelos
class Base(DeclarativeBase):
    pass

#Modelo
class Profesor(Base):
    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(200))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)

    #clave foranea fisica en la BD
    departamento_id: Mapped[int] = mapped_column(ForeignKey("departamentos.id"))

    #relacion ORM para navegacion orientada a objetos (acceder a su departamento)
    departamento: Mapped["Departamento"] = relationship(back_populates="profesores")

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus cursos)
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")

class Departamento(Base):
    __tablename__ = "departamentos"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus profesores)
    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")

class Curso(Base):
    __tablename__ = "cursos"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    creditos: Mapped[int] = mapped_column()

    #clave foranea fisica en la BD
    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"))

    #relacion ORM para navegacion orientada a objetos (acceder a su profesor)
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus clases)
    clases: Mapped[list["Clase"]] = relationship(back_populates="curso")

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus inscripciones/estudiantes)
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="curso")

class Clase(Base):
    __tablename__ = "clases"
    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(100))
    duracion_minutos: Mapped[int] = mapped_column()

    #clave foranea fisica en la BD
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"))
    
    #relacion ORM para navegacion orientada a objetos (acceder a su curso)
    curso: Mapped["Curso"] = relationship(back_populates="clases")

class Estudiante(Base):
    __tablename__ = "estudiantes"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    legajo: Mapped[int] = mapped_column()

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus inscripciones/cursos)
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="estudiante")

class Inscripcion(Base):
    __tablename__ = "inscripciones"
    fecha_inscripcion: Mapped[datetime] = mapped_column(DateTime)
    calificacion_final: Mapped[float] = mapped_column()

    #clave foranea fisica en la BD
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), primary_key=True)

    #clave foranea fisica en la BD
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiantes.id"), primary_key=True)

    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")

#Base de datos
engine = create_engine("sqlite://", echo=True)
#engine = create_engine("sqlite:///ejercicio-5.db")

#Crear tablas
Base.metadata.create_all(engine)

#INSERTAR
with Session(engine) as session:
    profesor1=Profesor(
        nombre = "Juan Carlos",
        email = "juan@gmail.com",
        fecha_ingreso = datetime(2022, 8, 31, 10, 30))

    profesor2=Profesor(
        nombre = "Laura Perez",
        email = "laura@gmail.com",
        fecha_ingreso = datetime(2023, 9, 30, 10, 30))

    profesor3=Profesor(
        nombre = "Camila Perez",
        email = "camila@gmail.com",
        fecha_ingreso = datetime(2024, 8, 23, 10, 30))

    depto1=Departamento(nombre = "Arte",)

    curso1=Curso(titulo = "Arte Contemporaneo", creditos = 10)
    clase1=Clase(tema = "Clase1", duracion_minutos = 45)

    curso2=Curso(titulo = "Arte 2", creditos = 5)
    clase2=Clase(tema = "Clase2", duracion_minutos = 45)

    estudiante1=Estudiante(nombre = "Lautaro Lopez", legajo = 1)
    estudiante2=Estudiante(nombre = "Marcos Lopez", legajo = 2)
    estudiante3=Estudiante(nombre = "Lucas Lopez", legajo = 3)

    profesor1.departamento = depto1
    profesor2.departamento = depto1
    profesor3.departamento = depto1

    profesor1.cursos.append(curso1)
    profesor2.cursos.append(curso2)

    curso1.clases.append(clase1)
    curso2.clases.append(clase2)

    session.add(estudiante1)
    session.add(estudiante2)
    session.add(estudiante3)
    session.add(clase1)
    session.add(clase2)
    session.add(curso1)
    session.add(curso2)
    session.add(depto1)
    session.add(profesor1)
    session.add(profesor2)
    session.add(profesor3)
    session.commit()  

#FUNCION
from sqlalchemy.exc import IntegrityError

def matricular_alumno(session, estudiante, curso, fecha_inscripcion, calificacion_final):
    try:
        inscripcion = Inscripcion(
            estudiante=estudiante, 
            curso=curso,
            fecha_inscripcion=fecha_inscripcion,
            calificacion_final=calificacion_final
        )

        session.add(inscripcion)
        session.commit()

        print("Estudiante matriculado")
    except IntegrityError:
        session.rollback()
        print("Error: estudiante ya estaba matriculado")

#USAR FUNCION - PROBAR ERROR
with Session(engine) as session:
    matricular_alumno(session, estudiante1, curso1, datetime(2024, 8, 23, 10, 30), 7.5)
    matricular_alumno(session, estudiante1, curso1, datetime(2024, 8, 24, 10, 30), 8.5)

#COMPROBACION ROLLBACK
with Session(engine) as session:
    inscripciones = session.scalars(select(Inscripcion)).all()

    for inscripcion in inscripciones:
        print(inscripcion.estudiante.nombre, inscripcion.curso.titulo, inscripcion.fecha_inscripcion)
