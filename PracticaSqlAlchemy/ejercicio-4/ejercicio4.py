from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, DateTime, ForeignKey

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


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@gmail.com", fecha_ingreso=datetime.now())
        curso_1 = Curso(titulo="Algoritimica y Programación 1", creditos=5, profesor=prof_1)
        curso_2 = Curso(titulo="Programación orientada a objetos", creditos=4, profesor=prof_1)
        
        sesion.add_all([prof_1, curso_1, curso_2])
        sesion.commit()
        