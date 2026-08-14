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
    departamento_id: Mapped[int | None] = mapped_column(ForeignKey("departamentos.id"), nullable=True)
    departamento: Mapped[Departamento | None] = relationship(back_populates="profesores")

    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")


class Curso(Base):
    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(150), nullable=False)
    creditos: Mapped[int] = mapped_column(nullable=False)
    profesor_id: Mapped[int | None] = mapped_column(ForeignKey("profesores.id"), nullable=True)

    profesor: Mapped[Profesor | None] = relationship(back_populates="cursos")


engine = create_engine("sqlite:///departamentos.db")
Base.metadata.create_all(engine)


def main():
    with Session(engine) as session:
        dept = session.query(Departamento).filter_by(nombre="Informatica").first()
        if dept is None:
            dept = Departamento(nombre="Informatica")
            session.add(dept)
            session.commit()

        profesor = session.query(Profesor).filter_by(email="ana.lopez@example.com").first()
        if profesor is None:
            profesor = Profesor(
                nombre="Ana Lopez",
                email="ana.lopez@example.com",
                fecha_ingreso=datetime(2020, 3, 15, 9, 0, 0),
                departamento=dept,
            )
            session.add(profesor)
            session.commit()

        cursos = [
            Curso(titulo="Python Basico", creditos=4, profesor=profesor),
            Curso(titulo="SQL Avanzado", creditos=5, profesor=profesor),
            Curso(titulo="Machine Learning", creditos=6, profesor=profesor),
        ]

        for curso in cursos:
            if not session.query(Curso).filter_by(titulo=curso.titulo).first():
                session.add(curso)

        session.commit()

        print("Cursos del profesor:")
        for curso in profesor.cursos:
            print(f"- {curso.titulo} ({curso.creditos} creditos)")

        print("\nProfesor asociado a cada curso:")
        for curso in session.query(Curso).filter_by(profesor_id=profesor.id):
            print(f"- {curso.titulo} -> {curso.profesor.nombre}")


if __name__ == "__main__":
    main()
