from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, Session
from sqlalchemy import String, DateTime, select

from config import Base, engine

class Profesor(Base):
    __tablename__ = "registro_profesores" 

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120))
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime)

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    
    with Session(engine) as sesion:
        
        prof_1 = Profesor(nombre="Facundo Cuell", email="fcuell@gmail.com", fecha_ingreso=datetime(2026, 2, 10))
        prof_2 = Profesor( nombre="Laura Martinez", email="lmartinez@gmail.com", fecha_ingreso=datetime.now())
        
        sesion.add_all([prof_1, prof_2])
        sesion.commit()
        
        print("Carga Exitosa en la Base de Datos")
        
    with Session(engine) as session:
        print("\nListado de Profesores Activos")
        
        consulta = select(Profesor)
        lista_profes = session.scalars(consulta).all()
        
        for profe in lista_profes:
            print(f"[{profe.id}] {profe.nombre} Contacto: {profe.email} Alta: {profe.fecha_ingreso}")