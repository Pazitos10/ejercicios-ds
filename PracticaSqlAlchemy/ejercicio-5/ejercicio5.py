from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, DateTime, ForeignKey, select

from config import Base, engine

class Profesor(Base):
    __tablename__ = "profesores" 
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)
    
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")


class Curso(Base):
    __tablename__ = "cursos"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    creditos: Mapped[int] = mapped_column()
    
    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    profesor: Mapped["Profesor"] = relationship(back_populates="cursos")
    
    clases: Mapped[list["Clase"]] = relationship(back_populates="curso")


class Clase(Base):
    __tablename__ = "clases"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(150))
    duracion_minutos: Mapped[int] = mapped_column()
    
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"))
    curso: Mapped["Curso"] = relationship(back_populates="clases")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@gmail.com", fecha_ingreso=datetime.now())
        curso_bd = Curso(titulo="Base de datos", creditos=5, profesor=prof_1)
        clase_1 = Clase(tema="Introducción a Postgres", duracion_minutos=90, curso=curso_bd)
        clase_2 = Clase(tema="Cardinalidades", duracion_minutos=120, curso=curso_bd)
        
        sesion.add_all([prof_1, curso_bd, clase_1, clase_2])
        sesion.commit()

    with Session(engine) as session:
        print("CLASES DEL CURSO")
        consulta = select(Curso).where(Curso.titulo == "Base de datos")
        curso_encontrado = session.scalars(consulta).first()
        
        if curso_encontrado:
            print(f"Curso: {curso_encontrado.titulo} (Profesor: {curso_encontrado.profesor.nombre})")
            
            for clase in curso_encontrado.clases:
                print(f" - {clase.tema} ({clase.duracion_minutos} min)")