from datetime import datetime
from sqlalchemy import create_engine, select, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

engine = create_engine("sqlite://", echo=False)

class Base(DeclarativeBase):
    pass

class Profesor(Base):

    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(20))
    email: Mapped[str] = mapped_column(String(20))
    fecha_ingreso: Mapped[datetime]

Base.metadata.create_all(engine)

def main():

    with Session(engine) as session:
        profe1 = Profesor(
            nombre="luca",
            email="luca@gmail",
            fecha_ingreso=datetime.now()
        )
        profe2 = Profesor(
            nombre="pepe",
            email="pepe@gmail",
            fecha_ingreso=datetime.now()
        )

        session.add(profe1)
        session.add(profe2)
        session.commit()

        profeBD= session.scalars(select(Profesor)).all()
        for p in profeBD:
            print(f"id: {p.id}, nombre: {p.nombre},mail: {p.email}, ingreso: {p.fecha_ingreso}\n")


if __name__ == "__main__":
    main()