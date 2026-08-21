from typing import Union, Literal
from pydantic import BaseModel, ValidationError

class Dispositivo(BaseModel):
    id_dispositivo: Union[int, str]
    
    tipo: Literal["sensor", "actuador", "gateway"]

if __name__ == "__main__":
    print("CASOS DE EXITO Comprobando Union")
    
    dispositivo_entero = Dispositivo(id_dispositivo=101, tipo="sensor")
    print(f"Instancia con ID entero: {dispositivo_entero}")
    
    dispositivo_string = Dispositivo(id_dispositivo="SN-998", tipo="gateway")
    print(f"Instancia con ID string: {dispositivo_string}")

    print("PRUEBAS DE ERRORES")
    
    try:
        Dispositivo(id_dispositivo=202, tipo="motor")
    except ValidationError:
        print("Error por usar un tipo invalido:\n")
        print(ValidationError)