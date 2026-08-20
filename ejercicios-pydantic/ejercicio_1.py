from typing import Annotated
from pydantic import BaseModel, Field, EmailStr, ValidationError

class Estudiante(BaseModel):
    legajo: Annotated[int, Field(gt = 0)]
    nombre_completo: Annotated[str, Field(min_length = 5)]
    email: EmailStr
    promedio: Annotated [float, Field(default = 0.0, ge = 0.0, le= 10.0)]

def main():
    
    try:
        est1 = Estudiante(legajo=-2, nombre_completo="Juan Perez", email="juan@mail.com")
    except ValidationError as e:
        print(e)
    print("\n")

    try:
        est2 = Estudiante(legajo=123, nombre_completo="pepe", email="juan@mail.com")
    except ValidationError as e:
        print(e)
    print("\n")
    
    try:
        est3 = Estudiante(legajo=123, nombre_completo="Juan Perez", email="el gmail de pepe")
    except ValidationError as e:
        print(e)
    print("\n")
    
    try:
        est4 = Estudiante(legajo=123, nombre_completo="Juan Perez", email="juan@mail.com", promedio=12)
    except ValidationError as e:
        print(e)
    print("\n")
    
if __name__ == "__main__":
    main()