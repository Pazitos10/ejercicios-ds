from typing import Literal, Union

from pydantic import BaseModel, ValidationError


class Dispositivo(BaseModel):
    id_dispositivo: Union[int, str]
    tipo: Literal['sensor', 'actuador', 'gateway']


def main():
    try:
        dispositivo_valido = Dispositivo(
            id_dispositivo='101',
            tipo='sensor'
        )
        print('Instancia válida:', dispositivo_valido)
    except ValidationError as e:
        print(f'Error de validación en la instancia válida: {e}')

    try:
        dispositivo_invalido = Dispositivo(
            id_dispositivo=3.14,
            tipo='sensor'
        )
        print('Instancia inválida:', dispositivo_invalido)
    except ValidationError as e:
        print(f'Error de validación en la instancia inválida: {e}')


if __name__ == "__main__":
    main() 