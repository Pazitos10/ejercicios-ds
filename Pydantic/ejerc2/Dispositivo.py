#Crear una instancia de este modelo para comprobar el uso del
#atributo id_dispositivo como Union de dos tipos de datos y
#otra instancia para comprobar el error de validación al utilizar
#valores inválidos

from typing import Union, Literal
from pydantic import BaseModel

class Dispositivo(BaseModel): 
    id_dispositivo: Union[int, str]
    tipo: Literal['sensor', 'actuador', 'gateway']


if __name__ == "__main__":

    dispositivo1 = Dispositivo(id_dispositivo=123, tipo='sensor')
    print("Dispositivo con id int:", dispositivo1)

    dispositivo2 = Dispositivo(id_dispositivo='123a', tipo='actuador')
    print("Dispositivo con id str:", dispositivo2)

    try:
        dispositivoError = Dispositivo(id_dispositivo=10, tipo='invalido')
    except Exception as e:
        print("Error:", e)

