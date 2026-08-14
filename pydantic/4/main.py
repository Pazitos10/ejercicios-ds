from pydantic import BaseModel, Field, EmailStr, ValidationError, field_validator

class UsuarioSistema(BaseModel):
    email: EmailStr
    nivel_acceso: int = Field(..., ge=1, le=5, description="Nivel de acceso entre 1 y 5")

    @field_validator('nivel_acceso')
    def validar_nivel_acceso(cls, v):
        if not (1 <= v <= 5):
            raise ValueError('El nivel de acceso debe estar entre 1 y 5')
        return v

def main():

    usuario_valido = UsuarioSistema(
                email="jajaprueba@gmail.com",
                nivel_acceso=3
            )
    print("Instancia valida:", usuario_valido)
            
    try:
        usuario_valido = UsuarioSistema(
            email="jajaprueba2@gmail.com",
            nivel_acceso=9
        )
    except ValidationError as e:
        print(f'Instancia invalida: {e}')