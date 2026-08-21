from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship
from sqlalchemy import String, DateTime, ForeignKey, select

from config import Base, engine

class Departamento(Base):
    __tablename__ = "departamentos"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    
    profesores: Mapped[list["Profesor"]] = relationship(back_populates="departamento")

class Profesor(Base):
    __tablename__ = "profesores" 
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)
    
    departamento_id: Mapped[int] = mapped_column(ForeignKey("departamentos.id"))
    
    departamento: Mapped["Departamento"] = relationship(back_populates="profesores")

if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        dit = Departamento(nombre="Sistemas")
        
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@gmail.com", fecha_ingreso=datetime(2026, 2, 10), departamento=dit)
        prof_2 = Profesor(nombre="Laura Martinez", email="lmartinez@gmail.com", fecha_ingreso=datetime.now(), departamento=dit)
        prof_3 = Profesor(nombre="Carlos Ruiz", email="cruiz@gmail.com", fecha_ingreso=datetime.now(), departamento=dit)
        
        sesion.add_all([dit, prof_1, prof_2, prof_3])
        sesion.commit()
                
    with Session(engine) as session:
        print("VERIFICANDO NAVEGACIÓN EN AMBOS SENTIDOS\n")
        
        print("Desde el Departamento:")
        depto_prueba = session.scalars(select(Departamento).where(Departamento.nombre == "Sistemas")).first()
        
        print(f"{depto_prueba.nombre}:")
        for profe in depto_prueba.profesores:
            print(f" - {profe.nombre}")
            
        print("\nDesde el Profesor:")
        profe_prueba = session.scalars(select(Profesor).where(Profesor.nombre == "Facundo Cuell")).first()
        
        print(f"El profesor {profe_prueba.nombre} pertenece al departamento de {profe_prueba.departamento.nombre}.")