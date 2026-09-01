from pydantic import BaseModel, Field
from typing import Optional, Annotated

COORDENADASGPS = Annotated[float, Field(ge=-90.0, le=90.0)]

class Ubicacion(BaseModel):
    longitud: COORDENADASGPS
    latitud: COORDENADASGPS
    etiqueta: Optional[str]=None

#tipo reutilizable
datos = {"longitud":-23.4, "latitud":45.72}
#datos = {"longitud":-23.4, "latitud":45.72, "etiqueta":"isla ayer"}

ubi1 = Ubicacion(**datos)
print(ubi1)

#datos = {"longitud":-100, "latitud":100}
#ubi2 = Ubicacion(**datos)
