#Base de modelos
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

#Modelo
from datetime import datetime
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

class Profesor(Base):
    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(200))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)

#Base de datos
from sqlalchemy import create_engine
#engine = create_engine("sqlite://", echo=True)
engine = create_engine("sqlite:///profesores.db")

#Crear tablas
Base.metadata.create_all(engine)

#INSERTAR
from sqlalchemy.orm import Session

with Session(engine) as session:
    profesor1=Profesor(
        nombre = "Juan Carlos",
        email = "juan@gmail.com",
        fecha_ingreso = datetime(2022, 8, 31, 10, 30))

    profesor2=Profesor(
        nombre = "Laura Perez",
        email = "laura@gmail.com",
        fecha_ingreso = datetime(2023, 9, 30, 10, 30))

    session.add(profesor1)
    session.add(profesor2)
    session.commit()

#MOSTRAR
from sqlalchemy import select

with Session(engine) as session:
    profesores = session.scalars(select(Profesor)).all()
    for profesor in profesores:
        print(profesor.id, profesor.nombre, profesor.email, profesor.fecha_ingreso)

