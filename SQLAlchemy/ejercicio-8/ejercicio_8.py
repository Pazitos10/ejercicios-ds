"""
Ejercicio 8 — Consultas y reportes

Escribir consultas utilizando las herramientas de SQLAlchemy para resolver los
siguientes reportes:

- Listar todos los cursos que dicta un profesor específico usando `join`.
- Obtener el promedio de calificaciones de un estudiante en particular
  utilizando funciones de agregación (`func.avg`).
- Contar cuántos estudiantes hay inscriptos en cada curso (`func.count`).
"""


from datetime import datetime
from pathlib import Path
from typing import Optional , List
from sqlalchemy import DateTime, ForeignKey, Integer, String, select, Float, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from sqlalchemy.engine import create_engine


# Base
class Base(DeclarativeBase):
    pass


class Profesor(Base):
    """Modelo de un profesor."""

    __tablename__ = "profesores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    fecha_ingreso: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    # CARDINALIDAD =(1,N)
    cursos: Mapped[list["Curso"]] = relationship(back_populates="profesor")

    def __repr__(self) -> str:
        return f"Profesor(id={self.id}, nombre='{self.nombre}')"


class Curso(Base):
    """Modelo de un curso."""

    __tablename__ = "cursos"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    creditos: Mapped[int] = mapped_column(Integer)
    profesor_id : Mapped[Optional[int]] = mapped_column(ForeignKey("profesores.id"))

    # Relación hacia Profesor
    # CARDINALIDAD =(0,1)
    profesor: Mapped[Optional["Profesor"]] = relationship("Profesor", back_populates="cursos")

    # Un curso tiene muchas clases (One-to-Many)
    # CARDINALIDAD =(1,N)
    clases: Mapped[list["Clase"]] = relationship("Clase", back_populates="curso")

    # Relación hacia la tabla de asociación
    # CARDINALIDAD =(0,N)
    inscripciones: Mapped[List["Inscripcion"]] = relationship(back_populates="curso", cascade="all, delete-orphan")

class Inscripcion(Base):
    __tablename__ = "inscripciones"

    # Claves foráneas que componen la relación
    estudiante_id: Mapped[int] = mapped_column(ForeignKey("estudiantes.id"), primary_key=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("cursos.id"), primary_key=True)

    fecha_inscripcion: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    calificacion_final: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Relaciones inversas hacia las entidades principales
    # CARDINALIDAD =(1,1)
    estudiante: Mapped["Estudiante"] = relationship(back_populates="inscripciones")
    # CARDINALIDAD =(1,1)
    curso: Mapped["Curso"] = relationship(back_populates="inscripciones")

    def __repr__(self) -> str:
        return f"Inscripcion(estudiante_id={self.estudiante_id}, curso_id={self.curso_id})"

    
class Estudiante(Base):
    __tablename__ = "estudiantes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    legajo: Mapped[str] = mapped_column(String(20), unique=True)

    # Relación hacia la tabla de asociación
    # CARDINALIDAD =(0,N)
    inscripciones: Mapped[List["Inscripcion"]] = relationship(back_populates="estudiante", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"Estudiante(id={self.id}, nombre='{self.nombre}', legajo='{self.legajo}')"

    
class Clase(Base):
    """Modelo de una clase."""

    __tablename__ = "clases"

    id: Mapped[int] = mapped_column(primary_key=True)
    tema: Mapped[str] = mapped_column(String(150))
    duracion_minutos: Mapped[int] = mapped_column(Integer)

    # CARDINALIDAD =(1,1)
    curso_id : Mapped[int] = mapped_column(ForeignKey("cursos.id"))

    curso: Mapped["Curso"] = relationship("Curso", back_populates="clases")

#  Configuración de la Base de Datos (en la misma carpeta del script)
DIRECTORIO_ACTUAL = Path(__file__).parent
RUTA_DB = DIRECTORIO_ACTUAL / "universidad.db"

engine = create_engine(f"sqlite:///{RUTA_DB}", echo=False)
Base.metadata.create_all(engine)

if __name__ == "__main__":

    with Session(engine) as session:
        # Creamos profesores
        prof_marcos = Profesor(nombre="Marcos Aguirre", email="marcos@email.org")
        prof_laura = Profesor(nombre="Laura Gómez", email="laura@email.org")
        
        # Creamos cursos
        curso_programacion = Curso(titulo="Programación I", creditos=5, profesor=prof_marcos)
        curso_matematica = Curso(titulo="Matemática", creditos=4, profesor=prof_laura)
        curso_fisica = Curso(titulo="Física", creditos=5, profesor=prof_marcos)

        # Creamos estudiantes
        estudiante_ana = Estudiante(nombre="Ana García", legajo="INF-101")
        estudiante_juan = Estudiante(nombre="Juan Pérez", legajo="INF-102")
        estudiante_lucia = Estudiante(nombre="Lucía Gómez", legajo="INF-103")

        # Inscribimos alumnos en diferentes cursos mediante el objeto Inscripcion
        inscripcion_1 = Inscripcion(estudiante=estudiante_ana, curso=curso_programacion, calificacion_final=9.5, fecha_inscripcion=datetime(2025, 3, 15))
        inscripcion_2 = Inscripcion(estudiante=estudiante_ana, curso=curso_matematica, calificacion_final=8.0, fecha_inscripcion=datetime(2024, 3, 16))
        inscripcion_3 = Inscripcion(estudiante=estudiante_juan, curso=curso_programacion, calificacion_final=7.5, fecha_inscripcion=datetime(2026, 3, 17))
        inscripcion_4 = Inscripcion(estudiante=estudiante_lucia, curso=curso_fisica, calificacion_final=9.0, fecha_inscripcion=datetime(2024, 3, 18))
        inscripcion_5 = Inscripcion(estudiante=estudiante_lucia, curso=curso_programacion, calificacion_final=8.5, fecha_inscripcion=datetime(2024, 3, 19))

        session.add_all([curso_programacion, curso_matematica, curso_fisica, estudiante_ana, estudiante_juan, estudiante_lucia, inscripcion_1, inscripcion_2, inscripcion_3, inscripcion_4, inscripcion_5])
        session.commit()

       
        # 1: Cursos dictados por un profesor usando JOIN
      
        profesor = "Marcos Aguirre"
        
        # Al usar select(Curso).join(Curso.profesor) forzamos un INNER JOIN explícito
        stmt_1 = (
            select(Curso)
            .join(Curso.profesor)
            .where(Profesor.nombre == profesor)
        )
        cursos_marcos = session.scalars(stmt_1).all()

        print(f"👨‍🏫 Cursos que dicta el profesor {profesor}:")
   
        for curso in cursos_marcos:
            print(f" └─ 📚 {curso.titulo} ({curso.creditos} créditos)")

        print("\n" + "=" * 60 + "\n")

        
        # 2: Promedio de calificaciones de un estudiante (func.avg)
        
        estudiante = "Ana García"

        # func.avg(...) aplica la función AVG() de SQL sobre la columna requerida
        stmt_2 = (
            select(func.avg(Inscripcion.calificacion_final))
            .join(Inscripcion.estudiante)
            .where(Estudiante.nombre == estudiante)
        )
        
        # En consultas de agregación que no devuelven entidades completas,
        # usamos session.execute() o session.scalar()
        promedio = session.scalar(stmt_2)

        if promedio is not None:
            print(f"📊 Promedio académico de {estudiante}: {promedio:.2f}")
        else:
            print(f"📊 {estudiante} no tiene calificaciones registradas.")

        print("\n" + "=" * 60 + "\n")

        
        # 3: Cantidad de estudiantes por curso (func.count + group_by)
        
        # Queremos el título del curso y la cantidad de inscriptos
        # outerjoin permite incluir también cursos sin inscriptos
        stmt_3 = (
            select(Curso.titulo, func.count(Inscripcion.estudiante_id).label("total_alumnos"))
            .join(Curso.inscripciones)
            .group_by(Curso.id, Curso.titulo)
        )

        # Como devolvemos tuplas (Curso.titulo, count), ejecutamos con session.execute()
        reporte_alumnos = session.execute(stmt_3).all()

        print("👥 Cantidad de estudiantes inscriptos por curso:")

        for titulo, total in reporte_alumnos:
            print(f" └─ 📘 {titulo} | Inscriptos: {total}")
