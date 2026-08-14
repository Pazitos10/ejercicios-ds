from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Profesor(Base):
    __tablename__ = "profesores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)

    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")


class Curso(Base):
    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100), nullable=False)
    creditos: Mapped[int] = mapped_column(nullable=False)

    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"), nullable=False)
    profesor: Mapped[Profesor] = relationship(back_populates="cursos")

    clases: Mapped[list["Clase"]] = relationship(back_populates="curso")


class Clase(Base):
    __tablename__ = "clases"

    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(200), nullable=False)
    duracion_minutos: Mapped[int] = mapped_column(nullable=False)

    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), nullable=False)
    curso: Mapped[Curso] = relationship(back_populates="clases")


engine = create_engine("sqlite:///cursos_clases.db")
Base.metadata.create_all(engine)


def main():
    with Session(engine) as session:
        profesor = session.query(Profesor).filter_by(nombre="Ana Lopez").first()
        if profesor is None:
            profesor = Profesor(nombre="Ana Lopez")
            session.add(profesor)
            session.commit()

        curso = session.query(Curso).filter_by(titulo="Python Avanzado").first()
        if curso is None:
            curso = Curso(titulo="Python Avanzado", creditos=6, profesor=profesor)
            session.add(curso)
            session.commit()

        clases = [
            Clase(tema="Introduccion", duracion_minutos=45, curso=curso),
            Clase(tema="Variables y tipos", duracion_minutos=60, curso=curso),
            Clase(tema="Funciones", duracion_minutos=50, curso=curso),
        ]

        for clase in clases:
            if not session.query(Clase).filter_by(tema=clase.tema, curso_id=curso.id).first():
                session.add(clase)

        session.commit()

        print("Curso:", curso.titulo)
        print("Profesor:", curso.profesor.nombre)
        print("Clases del curso:")
        for clase in curso.clases:
            print(f"- {clase.tema} ({clase.duracion_minutos} min)")

        print("\nConsulta ORM:")
        clases_del_curso = (
            session.query(Clase)
            .join(Curso)
            .filter(Curso.id == curso.id)
            .order_by(Clase.id)
            .all()
        )

        for clase in clases_del_curso:
            print(f"- {clase.tema} ({clase.duracion_minutos} min)")


if __name__ == "__main__":
    main()
