from typing import Annotated
from pydantic import BaseModel, Field, EmailStr, ValidationError

class UsuarioSistema(BaseModel):
    email:EmailStr
    nivel_acceso:Annotated[int, Field(ge=1 , le= 5)]

def main():    
    try:
        usuario= UsuarioSistema(email="gamailpepe", nivel_acceso=23)
        print("no atajo")
    except ValidationError as e:
        print("error: \n")
        print(e)

if __name__ == "__main__":
    main()