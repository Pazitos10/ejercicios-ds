"""
Construir un modelo PerfilUsuario que combine:
● username: string alfanumérico en minúsculas usando el
atributo pattern de Field y la expresión regular
r"^[a-z0-9_]{3,20}$"
● biografia: opcional, con un máximo de 200 caracteres.
● redes_sociales: lista opcional de strings, URLs o
nombres. (Ver Types/urls)
"""
from pydantic import BaseModel, Field, AnyUrl
from typing import Annotated, Optional, List

class PerfilUsuario(BaseModel):
    username: Annotated[str, Field(pattern=r"^[a-z0-9]{3,20}$")]
    biografia: Annotated[Optional[str], Field(max_length=200)] = None
    redes_sociales: Annotated[Optional[List[AnyUrl]], Field(max_items=5)] = None

if __name__ == "__main__":
    # Instancia válida
    perfil1 = PerfilUsuario(
        username="usuario123",
        biografia="Esta es mi biografía.",
        redes_sociales=["https://twitter.com/usuario"]
    )
    print(perfil1)

    # Instancia Invalida
    perfil1 = PerfilUsuario(
        username="usuario123",
        biografia="Esta es mi biografía.",
        redes_sociales=["Https.twitter.com.usuario"]
    )
    print(perfil1)

