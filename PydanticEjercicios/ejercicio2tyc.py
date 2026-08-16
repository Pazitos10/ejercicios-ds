"""
Crear un modelo Dispositivo que contenga:
● id_dispositivo: puede ser un entero o una cadena
● tipo: Literal que solo acepte los valores “sensor”,
“actuador” o “gateway”.
Crear una instancia de este modelo para comprobar el uso del
atributo id_dispositivo como Union de dos tipos de datos y
otra instancia para comprobar el error de validación al utilizar
valores inválidos.
"""
from pydantic import BaseModel, Field
from typing import Union, Literal

class Dispositivo (BaseModel):
    id_dispotivo: Union[int, str]
    tipo: Literal ["sensor", "actuador", "gateway"]


if __name__ == "__main__":
    #id_dispositivo como entero
    dispositivo1 = Dispositivo(id_dispotivos=123, tipo="sensor")
    print(dispositivo1)

    #id_dispositivo como cadena
    dispositivo2 = Dispositivo(id_dispotivos="abc123", tipo="actuador")
    print(dispositivo2)

    #tipo inválido
    dispositivo3 = Dispositivo(id_dispotivos=456, tipo="invalid_type")
    print(dispositivo3)

#Mostrar al profe y consultar