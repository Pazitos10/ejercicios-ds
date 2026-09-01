from pydantic import BaseModel, EmailStr, Field, ValidationError

class UsuarioSistema(BaseModel):
    email: EmailStr
    nivel_acceso: int=Field(ge=1, le=5)
    
#usuario1 = UsuarioSistema(email="alguien@gmail.com", nivel_acceso=4)
#print(usuario1)

# Instancia inválida
try:
    usuario1 = UsuarioSistema(email="alguiengmail.com", nivel_acceso=10)
except ValidationError as e:
    print(e)
