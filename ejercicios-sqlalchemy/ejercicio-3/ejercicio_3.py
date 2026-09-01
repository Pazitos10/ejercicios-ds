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

class Departamento(Base):
    __tablename__ = "departamentos"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))

    #relacion ORM para navegacion orientada a objetos (acceder a la lista de sus profesores)
    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")

#Base de datos
engine = create_engine("sqlite://", echo=True)
#engine = create_engine("sqlite:///ejercicio-3.db")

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

    profesor1.departamento = depto1
    profesor2.departamento = depto1
    profesor3.departamento = depto1

    session.add(depto1)
    session.add(profesor1)
    session.add(profesor2)
    session.add(profesor3)
    session.commit()  

#MOSTRAR
with Session(engine) as session:
    profesores = session.scalars(select(Profesor)).all()
    for profesor in profesores:
        print(profesor.id, profesor.nombre, profesor.departamento.nombre)

with Session(engine) as session:
    departamentos = session.scalars(select(Departamento)).all()
    for departamento in departamentos:
        print(departamento.id, departamento.nombre)

        for profesor in departamento.profesores:
            print(profesor.id, profesor.nombre)

