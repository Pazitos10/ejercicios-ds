from typing import Optional
from typing_extensions import Annotated

from pydantic import BaseModel, Field

CoordenadasGps = Annotated[float, Field(ge=-90, le=90, description="Coordenada GPS, debe estar entre -90 y 90")]

class Ubicacion(BaseModel):
    longitud: CoordenadasGps
    latitud: CoordenadasGps
    etiqueta: Optional[str] = None

if __name__ == "__main__":
    ubicacion1 = Ubicacion(longitud=45.0, latitud=90.0, etiqueta="Ubicación A")
    print("rueba de ubicacion CON etiqueta:", ubicacion1)

    ubicacion1 = Ubicacion(longitud=-45.0, latitud=-90.0)
    print("Prueba de ubicacion SIN etiqueta:", ubicacion1)

    try:
        ubicacionError = Unicacion(longitud=100.0, latitud=90.0)
    except Exception as e:
        print("Error:", e)

    
