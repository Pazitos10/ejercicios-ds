from typing import Annotated, Optional
from pydantic import BaseModel, Field, ValidationError

CoordenadaGPS = Annotated[float, Field (ge = -90.0, le = 90.0)]
class Ubicacion(BaseModel):
    latitud: CoordenadaGPS
    longitud: CoordenadaGPS
    etiqueta: Optional [str] = None

def main():

    ubi1 = Ubicacion(latitud=-12, longitud=-89.90, etiqueta="Trelew")
    print(ubi1,"\n")

    try:
        ubi2 = Ubicacion(latitud=120, longitud=-15.39)
    except ValidationError as e:
        print(f"error\n{e}")

    try:
        ubi3 = Ubicacion(latitud=50, longitud=-100)
    except ValidationError as e:
        print(f"error\n{e}")

if __name__ == "__main__":
    main()