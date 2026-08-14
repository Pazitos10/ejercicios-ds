from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Departamento(Base):
    __tablename__ = "departamentos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")


class Profesor(Base):
    __tablename__ = "profesores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    departamento_id: Mapped[int | None] = mapped_column(
        ForeignKey("departamentos.id"), nullable=True
    )
    departamento: Mapped[Departamento | None] = relationship(back_populates="profesores")


engine = create_engine("sqlite:///departamentos.db")
Base.metadata.create_all(engine)


def main():
    with Session(engine) as session:
        dept = session.query(Departamento).filter_by(nombre="Informatica").first()
        if dept is None:
            dept = Departamento(nombre="Informatica")
            session.add(dept)
            session.commit()

        profs = [
            Profesor(nombre="Ana Lopez", email="ana.lopez@example.com", fecha_ingreso=datetime(2020, 3, 15, 9, 0, 0), departamento=dept),
            Profesor(nombre="Luis Perez", email="luis.perez@example.com", fecha_ingreso=datetime(2021, 5, 10, 10, 30, 0), departamento=dept),
            Profesor(nombre="Maria Gomez", email="maria.gomez@example.com", fecha_ingreso=datetime(2023, 7, 1, 11, 45, 0), departamento=dept),
        ]

        for p in profs:
            if not session.query(Profesor).filter_by(email=p.email).first():
                session.add(p)

        session.commit()

        print("Departamento:", dept.nombre)
        for profesor in dept.profesores:
            print(f"- {profesor.nombre} -> {profesor.departamento.nombre}")

        print("\nProfesores:")
        for profesor in session.query(Profesor).filter_by(departamento_id=dept.id):
            print(f"- {profesor.nombre} -> {profesor.departamento.nombre}")


if __name__ == "__main__":
    main()
