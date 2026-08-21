from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, DateTime, ForeignKey, select

from config import Base, engine

class Departamento(Base):
    __tablename__ = "departamentos"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    
    profesores: Mapped[list["Profesor"]] = relationship()

class Profesor(Base):
    __tablename__ = "profesores" 
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)
    
    departamento_id: Mapped[int] = mapped_column(ForeignKey("departamentos.id"))

if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        dit = Departamento(nombre="Sistemas")
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@gmail.com", fecha_ingreso=datetime(2026, 2, 10), departamento_id=1)
        prof_2 = Profesor(nombre="Laura Martinez", email="lmartinez@gmail.com", fecha_ingreso=datetime.now(), departamento_id=1)
        
        sesion.add_all([dit, prof_1, prof_2])
        sesion.commit()
                
    with Session(engine) as session:
        print("Listado de Departamentos")
        
        consulta = select(Departamento)
        lista_deptos = session.scalars(consulta).all()
        
        for depto in lista_deptos:
            print(f"\nDepartamento: {depto.nombre}")
            
            for profe in depto.profesores:
                print(f" - [{profe.id}] {profe.nombre} Contacto: {profe.email}")