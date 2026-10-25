"""
Crear el archivo de configuración de la base de datos (puede ser
SQLite en memoria o archivo) y definir el primer modelo
Profesor con los campos: id, nombre, email y fecha_ingreso
(Ver DateTime).
Insertar un par de registros de prueba y mostrarlos por consola.
"""

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, Session
from dataBaseConfig import Base, engine as Engine
from datetime import datetime

class Profesor(Base):
    __tablename__ = "Profesor"
    id: Mapped[int]= mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100))
    fecha_ingreso: Mapped[DateTime] = mapped_column(DateTime)

Base.metadata.create_all(bind=Engine)

with Session(Engine) as session:
    # Insertar registros de prueba
    profesor1 = Profesor(nombre="Juan Pérez", email="correo1@mail.com", fecha_ingreso=datetime(2023, 1, 15))
    profesor2 = Profesor(nombre="María García", email="correo2@mail.com", fecha_ingreso=datetime(2023, 2, 20))
    session.add_all([profesor1, profesor2])
    session.commit()


if __name__ == "__main__":
    with Session(Engine) as session:
        profesores = session.query(Profesor).all()
        for profesor in profesores:
            print(f"ID: {profesor.id}, Nombre: {profesor.nombre}, Email: {profesor.email}, Fecha de Ingreso: {profesor.fecha_ingreso}")