from typing import Annotated, Optional
from pydantic import BaseModel, Field, ValidationError

CoordenadasGPS = Annotated[float, Field(ge= -90.0, le= 90.0)]

class Ubicacion(BaseModel):
    longitud: CoordenadasGPS
    latitud: CoordenadasGPS
    etiqueta: Optional[str] = None
    
if __name__ == "__main__":
    u1 = Ubicacion(longitud= 10.0, latitud= 20.0)
    print(u1)
    
    try:
        u2 = Ubicacion(longitud= -100.0, latitud= 200.0, etiqueta= "algo")
    except ValidationError as e:
        print(e)