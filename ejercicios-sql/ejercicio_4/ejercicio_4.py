from datetime import datetime
from sqlalchemy import create_engine, select, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship

engine = create_engine("sqlite://", echo=False)

class Base(DeclarativeBase):
    pass

class Curso(Base):
    __tablename__ = "curso"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(20))
    creditos: Mapped[int]
    id_profesor: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")

class Departamento(Base):
    __tablename__ = "departamento"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(20))

    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")

class Profesor(Base):
    __tablename__ = "profesores"
    id: Mapped[int] = mapped_column(primary_key=True)
    id_departamento: Mapped[int] = mapped_column(ForeignKey("departamento.id"))
    nombre: Mapped[str] = mapped_column(String(20))
    email: Mapped[str] = mapped_column(String(20))
    fecha_ingreso: Mapped[datetime]

    departamento: Mapped["Departamento"] = relationship(back_populates="profesores")
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")

Base.metadata.create_all(engine)

def main():
    with Session(engine) as session:
        depto1 = Departamento(nombre="depto1")
        depto2 = Departamento(nombre="depto2")

        profe1 = Profesor(nombre="luca", email="luca@gmail", fecha_ingreso=datetime.now())
        profe2 = Profesor(nombre="pepe", email="pepe@gmail", fecha_ingreso=datetime.now())
        profe3 = Profesor(nombre="juan", email="juan@gmail", fecha_ingreso=datetime.now())

        profe3.departamento = depto1
        profe1.departamento = depto1
        profe2.departamento = depto1

        curso_python = Curso(titulo="Python", creditos=5)
        curso_sql = Curso(titulo="SQL", creditos=4)
        
        profe1.cursos = [curso_python, curso_sql]

        session.add(depto1)
        session.add(depto2)
        session.add(profe1)
        session.add(profe2)
        session.add(profe3)

        session.commit()

        profeBD = session.scalars(select(Profesor)).all()
        
        for p in profeBD:
            print(f"profesor : {p.nombre}, departamento: {p.departamento.nombre}")
            print(f"Cursos dictados: {[c.titulo for c in p.cursos]}\n")

        print("otro sentido")

        deptoBD = session.scalars(select(Departamento).where(Departamento.nombre == "depto1")).first()

        print(f"El {deptoBD.nombre} tiene estos profesores:")

        for profe in deptoBD.profesores:
            print(f"- {profe.nombre} ({profe.email})")

if __name__ == "__main__":
    main()