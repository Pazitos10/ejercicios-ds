from pydantic import BaseModel, EmailStr, Field, ValidationError

class UsuarioSistema(BaseModel): 
    email: EmailStr
    nivel_acceso: int = Field(ge=1, le=5)

if __name__ == "__main__":
    try:
        usuario1 = UsuarioSistema(email="marialuisa", nivel_acceso=0)
        print(usuario1)
    except ValidationError as e: 
            print("Error de validación:", e)
            for error in e.errors():
                print(f"  - Campo: {error['loc'][0]}")
                print(f"    Mensaje: {error['msg']}")
                print(f"    Tipo de error: {error['type']}")
                print(f"    Valor recibido: {error.get('input', 'N/A')}")
                print()

    try:
        usuario2 = UsuarioSistema(email="marialuisa", nivel_acceso=2)
        print(usuario2)
    except ValidationError as e: 
            print("Error de validación:", e)
            for error in e.errors():
                print(f"  - Campo: {error['loc'][0]}")
                print(f"    Mensaje: {error['msg']}")
                print(f"    Tipo de error: {error['type']}")
                print(f"    Valor recibido: {error.get('input', 'N/A')}")
                print()

    try:
        usuario3 = UsuarioSistema(email="marialuisa@example.com", nivel_acceso=2)
        print(usuario3)
    except ValidationError as e: 
            print("Error de validación:", e)
            for error in e.errors():
                print(f"  - Campo: {error['loc'][0]}")
                print(f"    Mensaje: {error['msg']}")
                print(f"    Tipo de error: {error['type']}")
                print(f"    Valor recibido: {error.get('input', 'N/A')}")
                print()

    try:
        usuario4 = UsuarioSistema(email="marialuisa@example.com", nivel_acceso=0)
        print(usuario4)
    except ValidationError as e: 
        print("Error de validación:", e)
        for error in e.errors():
            print(f"  - Campo: {error['loc'][0]}")
            print(f"    Mensaje: {error['msg']}")
            print(f"    Tipo de error: {error['type']}")
            print(f"    Valor recibido: {error.get('input', 'N/A')}")
            print()