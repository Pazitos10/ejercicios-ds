"""
Ejercicio 9 — Transacciones y rollback

Implementar una función de negocio transaccional (por ejemplo, "Matricular
alumno") dentro de un bloque `try-except`.

- Si ocurre un error lógico o de integridad (como intentar inscribir a un
  alumno dos veces al mismo curso), invocar `session.rollback()` y capturar la
  excepción para cerrar la sesión de forma segura.
- Crear las instancias requeridas para forzar la excepción.
- Verificar manualmente que el rollback ocurrió como se esperaba.
"""

from datetime import datetime
from pathlib import Path
from typing import List, Optional
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, select , func
from sqlalchemy.engine import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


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

# Base de datos en memoria para el testeo
engine = create_engine("sqlite:///:memory:", echo=False)
Base.metadata.create_all(engine)


# 2. Función de negocio transaccional
def matricular_alumno(session: Session, estudiante_id: int, curso_id: int) -> bool:
    """Intenta matricular a un alumno en un curso dentro de una transacción segura.
    
    Si la operación falla, realiza rollback y devuelve False.
    """
    try:
        # Creamos la nueva instancia de inscripción
        nueva_inscripcion = Inscripcion(
            estudiante_id=estudiante_id,
            curso_id=curso_id,
            fecha_inscripcion=datetime.now()
        )
        session.add(nueva_inscripcion)
        
        # El commit enviará el INSERT a la base de datos
        session.commit()
        print(f"✅ ÉXITO: Estudiante #{estudiante_id} matriculado en Curso #{curso_id}.")
        return True

    except IntegrityError as err:
        # Si violamos la clave primaria compuesta o alguna otra restricción SQL
        session.rollback()
        print(f"⚠️  ERROR DE INTEGRIDAD: El estudiante #{estudiante_id} ya estaba inscripto en el curso #{curso_id}.")
        print(" └─ 🔄 Rollback ejecutado correctamente. Se revirtieron los cambios no guardados.")
        return False

    except Exception as err:
        # Captura de cualquier otro error no previsto
        session.rollback()
        print(f"❌ ERROR INESPERADO: {err}")
        print(" └─ 🔄 Rollback ejecutado.")
        return False


if __name__ == "__main__":

    # Instancias de datos
    with Session(engine) as session:
        curso_python = Curso(titulo="Python Avanzado", creditos=5)
        estudiante_pedro = Estudiante(nombre="Pedro Martínez", legajo="INF-201")

        session.add_all([curso_python, estudiante_pedro])
        session.commit()

        # Guardamos los IDs generados
        id_estudiante = estudiante_pedro.id
        id_curso = curso_python.id

    print()
    print(" PRUEBA DE TRANSACCIONES Y ROLLBACK")
    print("\n" + "-" * 60 + "\n")

    # TEST 1: Inserción válida inicial
    with Session(engine) as session:
        print("Intento de matriculación VÁLIDA:")
        matricular_alumno(session, id_estudiante, id_curso)

    print("\n" + "-" * 60 + "\n")

    # TEST 2: Intento de matriculación duplicada (Forzar IntegrityError)
    with Session(engine) as session:
        print("Intento de matriculación DUPLICADA (Debe fallar y hacer Rollback):")
        matricular_alumno(session, id_estudiante, id_curso)

    print("\n" + "-" * 60 + "\n")

    # TEST 3: Verificación manual de estado en la base de datos
    with Session(engine) as session:
        stmt = select(func.count(Inscripcion.estudiante_id)).where(
            Inscripcion.estudiante_id == id_estudiante,
            Inscripcion.curso_id == id_curso
        )
        total_inscripciones = session.scalar(stmt)

        print("Verificación final en la Base de Datos:")
        print(f" └─ Cantidad real de registros de inscripción para el alumno: {total_inscripciones}")

        assert total_inscripciones == 1, "Error: Debería haber exactamente 1 registro de inscripción."
        print(" └─ 🎯 Verificación exitosa: La base de datos mantuvo la consistencia.")