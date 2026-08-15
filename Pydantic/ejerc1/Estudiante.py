from pydantic import BaseModel, Field, EmailStr

class Estudiante(BaseModel):
    legajo: int 
    nombre_completo: str = Field(min_length=5)
    email: EmailStr
    promedio: float = Field(ge=0.0, le=10.0)

#Error: BaseModel.__init__() takes 1 positional argument but 5 were given --> toma nombre de arg = valor

if __name__ == "__main__":
    print("Creando instancias de Estudiante...")
    try:
        estudiante1 = Estudiante(legajo="legajo", nombre_completo="Juan Perez", email="juan.perez@example.com", promedio=9.0)
    except Exception as e:
        print(e)

    try:
        estudiante2 = Estudiante(legajo=10, nombre_completo="Ana", email="ana@example.com", promedio=8.5)
    except Exception as e:
        print(e)

    try:
        estudiante3 = Estudiante(legajo=11, nombre_completo="Luisina", email="luissss", promedio=7.5)
    except Exception as e:
        print(e)

    try:
        estudiante4 = Estudiante(legajo=13, nombre_completo="Maria Lopez", email="maria.lopez@example.com", promedio=12.3)
    except Exception as e:
        print(e)