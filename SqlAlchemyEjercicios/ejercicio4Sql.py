"""
Crear el modelo Curso (id, titulo, creditos).
Un profesor puede dictar muchos cursos, pero un curso es
dictado por un único profesor.
Añadir la clave foránea profesor_id en Curso y la relación
correspondiente en ambos modelos (Profesor y Curso).
"""
# Back_populetes sirve para decir que los correspondientes atributos representan los lados de la misma relación. 

from sqlalchemy import String, DateTime, ForeignKey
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
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(50))
    creditos: Mapped[int] = mapped_column(int)
    profesor_id: Mapped[int] = ForeignKey("Profesor.id")
    profesor: Mapped["Profesor"] = relationship(back_populates="Cursos")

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

    session.commit()


# if __name__ == "__main__":
#     with Session(Engine) as session:
#         #Para mostrar a todos los profesores
#         profesores = session.query(Profesor).all()
#         for profesor in profesores:
#             print(f"ID: {profesor.id}, Nombre: {profesor.nombre}, Email: {profesor.email}, Fecha de Ingreso: {profesor.fecha_ingreso}, departamento: {profesor.departamento.nombre}")

#         #Para mostrar la lista de profesores por departamento
#         departamentos = session.query(Departamento).all()
#         for departamento in departamentos: 
#             print(f"Los profesores en el {departamento.nombre} son: ")
#             for profesor in departamento.profesores: 
#                 print(f"ID: {profesor.id}, Nombre: {profesor.nombre}")
        