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


Base.metadata.create_all(create_engine("sqlite:///departamentos.db"))


def main():
    engine = create_engine("sqlite:///departamentos.db", echo=False)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        dept_informatica = session.query(Departamento).filter_by(nombre="Informatica").first()
        if dept_informatica is None:
            dept_informatica = Departamento(nombre="Informatica")
            session.add(dept_informatica)

        dept_matematicas = session.query(Departamento).filter_by(nombre="Matematicas").first()
        if dept_matematicas is None:
            dept_matematicas = Departamento(nombre="Matematicas")
            session.add(dept_matematicas)

        session.commit()

        if not session.query(Profesor).filter_by(email="ana.lopez@example.com").first():
            session.add_all(
                [
                    Profesor(
                        nombre="Ana López",
                        email="ana.lopez@example.com",
                        fecha_ingreso=datetime(2020, 3, 15, 9, 0, 0),
                        departamento=dept_informatica,
                    ),
                    Profesor(
                        nombre="Pedro Ruiz",
                        email="pedro.ruiz@example.com",
                        fecha_ingreso=datetime(2022, 7, 10, 10, 30, 0),
                        departamento=dept_matematicas,
                    ),
                ]
            )
            session.commit()

        print("Departamentos y profesores:")
        for departamento in session.query(Departamento).order_by(Departamento.id):
            print(f"- Departamento: {departamento.nombre}")
            for profesor in departamento.profesores:
                print(f"  * {profesor.nombre} - {profesor.email} - {profesor.fecha_ingreso}")


if __name__ == "__main__":
    main()
