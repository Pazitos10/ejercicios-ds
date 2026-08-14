from pydantic import BaseModel, Field, EmailStr, HttpUrl, ValidationError, field_validator
from typing import Union

class PerfilUsuario(BaseModel):
    username: str = Field(..., regex=r'^[a-zA-Z0-9_]{3,20}$')
    biografia: str = Field(..., max_length=200)
    redes_sociales: Union[None, list[str], list[HttpUrl]] = Field(default=None)

def main():
    usuario_valido = PerfilUsuario(
        username="usuario123",
        biografia="hola",
        redes_sociales=["https://twitter.com/usuario", "https://linkedin.com/in/usuario"]
    )
    print("Instancia valida:", usuario_valido)
        