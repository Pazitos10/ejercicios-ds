from pydantic import BaseModel, ValidationError
from typing import Union, Literal

class Dispositivo(BaseModel):
    id_dispositivo: Union[int, str]
    tipo: Literal["sensor", "actuador", "gateway"]
    
if __name__ == "__main__":
    dis1 = Dispositivo(id_dispositivo=105, tipo="sensor")
    print(dis1)
    
    dis2 = Dispositivo(id_dispositivo="dispositivo", tipo="actuador")
    print(dis2)
    
    try:
        dis3 = Dispositivo(id_dispositivo="Disp_99", tipo="juguete")
    except ValidationError as e:
        print(e)