from pydantic import BaseModel, Field, EmailStr, ValidationError

class Estudiante(BaseModel):
    legajo: int = Field(gt=0)

    nombre_completo: str = Field(min_length=5)
    
    email: EmailStr
    
    promedio: float = Field(default=0.0, ge=0.0, le=10.0)

if __name__ == "__main__":
    print("CASO DE EXITO")
    estudiante_valido = Estudiante(legajo=123, nombre_completo="Facundo", email="facu@mail.com")
    print(estudiante_valido)

    print("PRUEBAS DE ERRORES")
    
    try:
        Estudiante(legajo=-5, nombre_completo="Facundo", email="facu@mail.com")
    except ValidationError:
        print("Error en Legajo:\n", ValidationError, "\n")

    try:
        Estudiante(legajo=123, nombre_completo="Ana", email="ana@mail.com")
    except ValidationError:
        print("Error en Nombre:\n", ValidationError, "\n")

    try:
        Estudiante(legajo=123, nombre_completo="Facundo", email="esto_no_es_un_mail")
    except ValidationError:
        print("Error en Email:\n", ValidationError, "\n")

    try:
        Estudiante(legajo=123, nombre_completo="Facundo", email="facu@mail.com", promedio=11.5)
    except ValidationError:
        print("Error en Promedio:\n", ValidationError, "\n")