from typing import Union, Literal
from pydantic import BaseModel, ValidationError

class Dispositivo (BaseModel):
    id_dispositivo: Union[int, str]
    tipo: Literal["sensor", "actuador", "gateway"]

def main():
    disp1 = Dispositivo(id_dispositivo = 1, tipo = "sensor")
    print(disp1,"\n")

    disp2 = Dispositivo(id_dispositivo = "id 2", tipo = "actuador")
    print(disp2,"\n")

    try:
        disp3 = Dispositivo(id_dispositivo = "id 2", tipo = "televisor")
        print(disp3,"\n")
    except ValidationError as e:
        print(f"error:\n {e}")

if __name__ == "__main__":
    main()