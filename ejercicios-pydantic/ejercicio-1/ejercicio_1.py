from pydantic import BaseModel, Field, EmailStr

class Estudiante(BaseModel):
    legajo: int = Field(gt=0)
    nombre_completo: str = Field(min_length=5)
    email: EmailStr
    promedio: float = Field(ge=0.0, le=10.0, default=0.0)

datos = {"legajo":"123", "nombre_completo":"belen", "email": "belenllampa@gmail.com", "promedio":"5.2"}
est1 = Estudiante(**datos)
print(est1)

#error legajo
#datos = {"legajo":"-2", "nombre_completo":"belen", "email": "belenllampa@gmail.com", "promedio":"5.2"}
#est1 = Estudiante(**datos)

#error nombre
#datos = {"legajo":"123", "nombre_completo":"ds", "email": "belenllampa@gmail.com", "promedio":"5.2"}
#est1 = Estudiante(**datos)

#error email
#datos = {"legajo":"123", "nombre_completo":"belen", "email": "belenllampagmail.com", "promedio":"5.2"}
#est1 = Estudiante(**datos)

#error promedio
#datos = {"legajo":"123", "nombre_completo":"belen", "email": "belenllampa@gmail.com", "promedio":"12.3"}
#est1 = Estudiante(**datos)

