from pydantic import BaseModel, Field, EmailStr, field_validator

class Estudiante(BaseModel):
    legajo: int
    nombre_completo: str
    email: EmailStr
    promedio: float

    @field_validator('nombre_completo')
    def nombre_completo_valido(cls, v):
        if len(v) < 2:
            raise ValueError('El nombre completo debe tener al menos 2 caracteres')
        return v

    @field_validator('promedio')
    def promedio_valido(cls, v):
        if v < 0 or v > 10:
            raise ValueError('El promedio debe estar entre 0 y 10')
        return v

def main():
    try:
        estudiante = Estudiante(
            legajo=12345,
            nombre_completo='Juan Pérez',
            email='juan.perez@example.com',
            promedio=8.5
        )
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main() 