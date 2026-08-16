#Crear un modelo Estudiante que contenga:
#● legajo: entero positivo
#● nombre_completo: string de al menos 5 caracteres
#● email: string con formato de correo electrónico
#● promedio: float entre 0.0 y 10.0 con valor por defecto de
#0.0
#Crear una instancia por cada posible error de validación para
#observar el mensaje que nos da Python al utilizar valores
#inválidos.

from Pydantic import BaseModel, Field, EmailStr
from typing import Annotated


class estudiante (BaseModel):
    legajo: int = Field(gt= 0, description="El legajo debe ser un entero positivo")
    nombreCompleto: str = Field(min_length=5, description="El nombre debe tener al menos 5 caracteres")
    email: EmailStr
    promedio: Annotated [float, Field(ge=0.0, le=10.0, default=0.0,  description="Promedio del estudiante entre 0.0 y 10.0")] 

if __name__ == "__main__":

    #legajo negativo
    estudiante1 = estudiante(legajo=-1, nombreCompleto="Juan Perez", email="generico@mail.com", promedio=8.5)

    #nombre con menos de 5 caracteres
    estudiante1 = estudiante(legajo=12, nombreCompleto="Ana", email="generico2@mail.com", promedio=8.0)

    #email con formato incorrecto
    estudiante1 = estudiante(legajo=30, nombreCompleto="Carlos Perez", email="generico8mail4com", promedio=9.0)

    #promedio fuera del rango
    estudiante1 = estudiante(legajo=25, nombreCompleto="Pablo Dominguez", email="generico4@mail.com", promedio=11.0)


