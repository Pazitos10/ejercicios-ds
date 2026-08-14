from typing import Optional, Union
from pydantic import BaseModel, Field, AnyUrl, ValidationError

class PerfilUsuario(BaseModel):
    username: str = Field(pattern=r"^[a-z0-9_]{3,20}$")
    
    biografia: Optional[str] = Field(default=None, max_length=200)
    
    redes_sociales: Optional[list[Union[str, AnyUrl]]] = None

if __name__ == "__main__":
    print("CASO DE EXITO\n")
    
    perfil_valido = PerfilUsuario(
        username="facundo_123",
        biografia="Estudiante de la unpsjb y le gustan los autos.",
        redes_sociales=["twitter.com/facu", "https://github.com/CuellFacundo"]
    )
    print(perfil_valido)
    
    print("PRUEBAS DE ERRORES\n")
    
    try:
        perfil_invalido = PerfilUsuario(
            username="Facu-Admin!!!!", 
            biografia="A" * 201 
        )
    except ValidationError:
        print("Se detectaron errores:\n")
        print(ValidationError)