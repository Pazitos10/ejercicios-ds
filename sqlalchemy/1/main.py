from datetime import datetime

from sqlalchemy import DateTime, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine("sqlite:///profesor.db", echo=False)


class Base(DeclarativeBase):
    pass


class Profesor(Base):
    __tablename__ = "profesor"

    id: Mapped[int] = mapped_column(primary_key=True)   
    nombre: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)


Base.metadata.create_all(engine)


def main():
    with Session(engine) as session:
        profesor_existente = session.query(Profesor).filter_by(email="juan.perez@example.com").first()

        if profesor_existente is None:
            nuevo_profesor = Profesor(
                nombre="Juan Pérez",
                email="juan.perez@example.com",
                fecha_ingreso=datetime(2024, 6, 1, 10, 0, 0),
            )
            session.add(nuevo_profesor)
            session.commit()
            print("Profesor insertado correctamente.")
        else:
            print(f"El profesor ya existe: {profesor_existente.nombre}")

    with Session(engine) as session:
        profesor = session.query(Profesor).filter_by(nombre="Juan Pérez").first()
        if profesor:
            print(f"Profesor encontrado: {profesor.nombre}, Email: {profesor.email}, Fecha de ingreso: {profesor.fecha_ingreso}")

if __name__ == "__main__":
    main()