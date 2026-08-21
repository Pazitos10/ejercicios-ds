from pydantic import BaseModel, Field, EmailStr, ValidationError

class UsuarioSistema(BaseModel):
    email: EmailStr
    
    nivel_acceso: int = Field(ge=1, le=5)

if __name__ == "__main__":
    print("INTENTO CON DATOS INCORRECTOS\n")

    try:
        usuario_invalido = UsuarioSistema(email="admin_1234_a", nivel_acceso=9)
        
    except ValidationError:
        print("Error de validacion\n")
        print(ValidationError)