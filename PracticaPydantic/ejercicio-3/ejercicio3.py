from typing import Annotated, Optional
from pydantic import BaseModel, Field, ValidationError

CoordenadaGPS = Annotated[float, Field(ge=-90.0, le=90.0)]

class Ubicacion(BaseModel):
    latitud: CoordenadaGPS
    longitud: CoordenadaGPS
    
    etiqueta: Optional[str] = None          #por defecto none

if __name__ == "__main__":
    print("CASO DE EXITO")
    
    ubicacion_valida = Ubicacion(latitud=-43.2533, longitud=-65.3095, etiqueta="Centro")
    print(f"Ubicacion creada correctamente:\n{ubicacion_valida}")
    
    ubicacion_sin_etiqueta = Ubicacion(latitud=10.5, longitud=50.2)
    print(f"\nUbicacion sin etiqueta:\n{ubicacion_sin_etiqueta}")

    print("PRUEBAS DE ERRORES")
    
    try:
        Ubicacion(latitud=150.0, longitud=-65.3095, etiqueta="Lugar Inexistente")
    except ValidationError:
        print("Error al usar coordenadas fuera de rango (-90 a 90):\n")
        print(ValidationError)