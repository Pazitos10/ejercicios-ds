"""
Escribir consultas utilizando las herramientas de SQLAlchemy
para resolver los siguientes reportes:
● Listar todos los cursos que dicta un profesor específico
usando join.
● Obtener el promedio de calificaciones de un estudiante en
particular utilizando funciones de agregación (func.avg).
● Contar cuántos estudiantes hay inscriptos en cada curso
(func.count).
"""
# Back_populetes sirve para decir que los correspondientes atributos representan los lados de la misma relación. 
from sqlalchemy import String, DateTime, ForeignKey,Integer,select, func
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from dataBaseConfig import Base, engine as Engine
from datetime import datetime

class Profesor(Base):
    __tablename__ = "Profesor"
    id: Mapped[int]= mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100))
    fecha_ingreso: Mapped[DateTime] = mapped_column(DateTime)
    departamento_id: Mapped[int] = mapped_column(ForeignKey("Departamento.id"))
    departamento: Mapped["Departamento"] = relationship(back_populates="profesores") #Tiene relacion con la clase departamento
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")
    
class Departamento(Base):
    __tablename__ = "Departamento"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento") #Un departamento tiene una lista de profesores

class Curso (Base):
    __tablename__ = "Curso"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(50))
    creditos: Mapped[int] = mapped_column(Integer)
    profesor_id: Mapped[int] = mapped_column(ForeignKey("Profesor.id"))
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")
    clases: Mapped[list["Clase"]] = relationship(back_populates="curso")
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="curso")

class Clase (Base):
    __tablename__ = "Clase"
    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(100))
    duracion_minutos: Mapped[int] = mapped_column(Integer)
    curso_id: Mapped[int] = mapped_column(ForeignKey("Curso.id"))
    curso: Mapped["Curso"] = relationship(back_populates="clases")

class Estudiante(Base):
    __tablename__ = "Estudiante"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    legajo: Mapped[int] = mapped_column(Integer)
    inscripciones: Mapped[list["Inscripcion"]] = relationship(back_populates="estudiante")

class Inscripcion(Base):
    __tablename__ = "Inscripcion"
    #De la siguiente manera se puede hacer una tabla con clave primaria compuesta 
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("Estudiante.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("Curso.id"),primary_key=True)
    # Se genera la relacion
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")   
    fecha_inscripcion: Mapped[DateTime] = mapped_column(DateTime)
    calificacion_final: Mapped[float] = mapped_column()

Base.metadata.create_all(bind=Engine)

with Session(Engine) as session:
    # Insertar registros de prueba
    departamento1 = Departamento(nombre="Departamento de Matemáticas")
    departamento2 = Departamento(nombre="Departamento de Física")
    session.add_all([departamento1, departamento2])

    profesor1 = Profesor(nombre="Juan Pérez", email="correo1@mail.com", fecha_ingreso=datetime(2023, 1, 15),departamento=departamento1)
    profesor2 = Profesor(nombre="María García", email="correo2@mail.com", fecha_ingreso=datetime(2023, 2, 20),departamento=departamento1)
    profesor3 = Profesor(nombre="Clara Hernandez", email="correo3@mail.com", fecha_ingreso=datetime(2024, 8, 30),departamento=departamento1)
    profesor4 = Profesor(nombre="Jose Manuel", email="correo4@mail.com", fecha_ingreso=datetime(2025, 4, 14),departamento=departamento1)
    profesor5 = Profesor(nombre="Pedro Alonso", email="correo5@mail.com", fecha_ingreso=datetime(2023, 5, 27),departamento=departamento2)
    profesor6 = Profesor(nombre="Silvio Gonzales", email="correo6@mail.com", fecha_ingreso=datetime(2024, 7, 8),departamento=departamento2)
    profesor7 = Profesor(nombre="Sandra Dominguez", email="correo7@mail.com", fecha_ingreso=datetime(2023, 2, 20),departamento=departamento2)
    profesor8 = Profesor(nombre="Carlos Herrera", email="correo8@mail.com", fecha_ingreso=datetime(2025, 10, 14),departamento=departamento2)
    session.add_all([profesor1, profesor2, profesor3, profesor4, profesor5, profesor6, profesor7, profesor8])

    curso1 = Curso(titulo="Matemática Discreta", creditos=6, profesor=profesor1)
    curso2 = Curso(titulo="Física General",creditos=5,profesor=profesor5)
    session.add_all([curso1,curso2])

    clase1 = Clase(tema="Introducción a la lógica",duracion_minutos=60,curso=curso1)
    clase2 = Clase(tema="Proposiciones y conectores lógicos",duracion_minutos=90,curso=curso1)
    clase3 = Clase(tema="Tablas de verdad",duracion_minutos=75,curso=curso1)
    clase4 = Clase(tema="Movimiento rectilíneo uniforme",duracion_minutos=60,curso=curso2)
    clase5 = Clase(tema="Leyes de Newton",duracion_minutos=90,curso=curso2)
    clase6 = Clase(tema="Trabajo y energía",duracion_minutos=75,curso=curso2)
    session.add_all([clase1,clase2,clase3,clase4,clase5,clase6])

    estudiante1 = Estudiante(nombre="Casandra",legajo=1001)
    estudiante2 = Estudiante(nombre="Juan",legajo=1002)
    estudiante3 = Estudiante(nombre="Enzo",legajo=1003)
    estudiante4 = Estudiante(nombre="Pedro",legajo=1004)
    session.add_all([estudiante1,estudiante2,estudiante3,estudiante4])

    inscripcion1 = Inscripcion(estudiante=estudiante1,curso=curso1,fecha_inscripcion=datetime(2026, 8, 1),calificacion_final=9.0)
    inscripcion2 = Inscripcion(estudiante=estudiante1,curso=curso2,fecha_inscripcion=datetime(2026, 8, 2),calificacion_final=8.0)
    inscripcion3 = Inscripcion(estudiante=estudiante2,curso=curso1,fecha_inscripcion=datetime(2026, 8, 3),calificacion_final=7.0)
    inscripcion4 = Inscripcion(estudiante=estudiante3,curso=curso1,fecha_inscripcion=datetime(2026, 8, 4),calificacion_final=10.0)
    inscripcion5 = Inscripcion(estudiante=estudiante3,curso=curso2,fecha_inscripcion=datetime(2026, 8, 5),calificacion_final=9.0)
    inscripcion6 = Inscripcion(estudiante=estudiante4,curso=curso2,fecha_inscripcion=datetime(2026, 8, 6),calificacion_final=6.0)
    session.add_all([inscripcion1,inscripcion2,inscripcion3,inscripcion4,inscripcion5,inscripcion6])

    session.commit()


if __name__ == "__main__":
    with Session(Engine) as session:
    #Listar todos los cursos que dicta un profesor específico usando join.
        consulta = (select(Curso).join(Profesor).where(Profesor.id == 1))

        resultado = session.scalars(consulta).all()
        for curso in resultado:
            print(f"{curso.titulo}")

    #Obtener el promedio de calificaciones de un estudiante en particular utilizando funciones de agregación (func.avg).
        consulta2 = (select(func.avg(Inscripcion.calificacion_final)).join(Estudiante).where(Estudiante.id == 1))

        promedio = session.scalar(consulta2)
        print(f"El promedio es de: {promedio}")

    #Contar cuántos estudiantes hay inscriptos en cada curso (func.count).
        consulta3 = (select(Curso.titulo,func.count(Inscripcion.estudiante_id)).join(Inscripcion).group_by(Curso.id))

        resultados = session.execute(consulta3).all()
        for titulo, cantidad in resultados:
            print(f"{titulo}: {cantidad} estudiantes")
