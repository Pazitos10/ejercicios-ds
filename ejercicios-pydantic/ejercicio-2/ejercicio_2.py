from pydantic import BaseModel
from typing import Union, Literal

class Dispositivo(BaseModel):
    id_dispositivo: Union[int, str]
    tipo: Literal["sensor", "actuador", "gateway"]

#int
datos = {"id_dispositivo":123, "tipo":"sensor"}

#str
#datos = {"id_dispositivo":"ABC", "tipo":"actuador"}

disp1 = Dispositivo(**datos)
print(disp1)

#error tipo
#datos = {"id_dispositivo":"ABC", "tipo":"electrico"}
#disp2 = Dispositivo(**datos)
