from typing import Optional, List
from pydantic import BaseModel, Field, AnyUrl, ValidationError

class PerfilUsuario(BaseModel):
    username: str = Field(pattern=r"^[a-z0-9_]{3,20}$")
    biografia: Optional[str] = Field(default=None, max_length=200) #Opcional con maximo de caracteres
    redes_sociales: Optional[List[AnyUrl]] = None # Lista opcional de caulquier tipo de URL https://pydantic.dev/docs/validation/2.0/api/pydantic/networks/#pydantic.networks.AnyUrl

if __name__ == "__main__":
    #Caso valido con datos completos
    try:
        perfil1 = PerfilUsuario(
            username="usuario_123",
            biografia="USUARIO 1",
            redes_sociales=["https://github.com/usuario", "https://linkedin.com/in/usuario"]
        )
        print("Perfil:", perfil1)
    except ValidationError as e:
        print("error:", e)

    #Caso valido sin los datos opcionales
    try:
        perfil2 = PerfilUsuario(
            username="usuario_456"
        )
        print("Perfil:", perfil2)
    except ValidationError as e:
        print("error:", e)

    #Caso invalido con username incorrecto
    try:
        perfil3 = PerfilUsuario(username="usuario@123")
        print("Perfil:", perfil3)
    except ValidationError as e:
        print("error:", e)

    #Caso invalido con biografia demasiado larga
    try:
        perfil4 = PerfilUsuario(
            username="usuario_123",
            biografia="a" * 250,
            redes_sociales=[]
        )
        print("Perfil:", perfil4)
    except ValidationError as e:
        print("error:", e)

    