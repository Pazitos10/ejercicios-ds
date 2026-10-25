"""
Crear un tipo reutilizable CoordenadaGPS con Annotated que
sea un float entre -90.0 y 90.0.
Luego, implementa un modelo Ubicacion que use este tipo
de dato para sus atributos: longitud y latitud y que además
tenga un atributo opcional etiqueta (string).
Crear una instancia de este modelo para comprobar el uso del
tipo reutilizable, mostrando por pantalla lo que tenga la
instancia.
Crear otra instancia para comprobar el error de validación al
utilizar valores inválidos de latitud/longitud.
"""

from pyclbr import Class

from pydantic import BaseModel, Field
from typing import Annotated, Optional

CoordenadaGPS = Annotated[float, Field(ge=-90.0, le=90.0)]

class Ubicacion(BaseModel):
    longitud: CoordenadaGPS
    latitud: CoordenadaGPS
    etiqueta: Optional[str] = None

if __name__ == "__main__":
    #Instancia válida
    ubicacion1 = Ubicacion(longitud=45.0, latitud=-30.0, etiqueta="Parque")
    print(ubicacion1)

    #Instancia inválida
    ubicacion2 = Ubicacion(longitud=100.0, latitud=-95.0)
    print(ubicacion2)