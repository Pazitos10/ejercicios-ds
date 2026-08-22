from pydantic import BaseModel, ValidationError, EmailStr, Field
from typing import Annotated

class UsuarioSistema(BaseModel):
    email: EmailStr
    nivel_acceso: Annotated[int, Field(ge= 1, le= 5)]
    
if __name__ == "__main__":
    try:
        usr1 = UsuarioSistema(email= "pepe", nivel_acceso= 0)
    except ValidationError as v:
        print(v)
    
    try:
        usr2 = UsuarioSistema(email= "pepe@gmail.com", nivel_acceso= 6)
    except ValidationError as v:
        print(v)