from pydantic import BaseModel, Field, EmailStr, ValidationError, field_validator


class CoordenadaGPS(BaseModel):
    latitud: float = Field(..., ge=-90, le=90, description="Latitud en grados (-90 a 90)")
    longitud: float = Field(..., ge=-180, le=180, description="Longitud en grados (-180 a 180)")

    @field_validator('latitud')
    def validar_latitud(cls, v):
        if not (-90 <= v <= 90):
            raise ValueError('La latitud debe estar entre -90 y 90 grados')
        return v

    @field_validator('longitud')
    def validar_longitud(cls, v):
        if not (-180 <= v <= 180):
            raise ValueError('La longitud debe estar entre -180 y 180 grados')
        return v

def main():
    valido = CoordenadaGPS(
        latitud=45.0,
        longitud=90.0
    )
    print("Instancia valida:", valido)

    try:
        invalido = CoordenadaGPS(
            latitud=100.0,
            longitud=200.0
        )
    except ValidationError as e:
        print(f'Instancia invalida: {e}')

if __name__ == "__main__":
    main()