from pydantic import BaseModel, Field, EmailStr

class Estudiante(BaseModel):
    legajo: int = Field(gt=0)
    nombre_completo: str = Field(min_length=5)
    email: EmailStr
    promedio: float = Field(default=0.0, ge=0.0, le=10.0)
    
if __name__ == "__main__":
    try:
        e1 = Estudiante(legajo= -1, nombre_completo= "pepe algo", email= "pepe@gmail.com")
    except Exception as e:
        print(e)
    try:
        e2 = Estudiante(legajo= 1, nombre_completo= "juan", email= "juan@gmail.com")
    except Exception as e:
        print(e)
    try:
        e3 = Estudiante(legajo= 2, nombre_completo= "pepito", email= "pepito")
    except Exception as e:
        print(e)
    try:
        e4 = Estudiante(legajo= 3, nombre_completo= "julian", email= "julian@gmail.com", promedio= 11.5)
    except Exception as e:
        print(e)