import sys

def capitalizar(txt):
    return txt.capitalize()

def holaMundo(mensaje):
    mensaje_cap = capitalizar(mensaje)
    print(f"!Hola {mensaje_cap}¡")
    input()

if __name__ == "__main__":
    mensaje = sys.argv[1]
    holaMundo(mensaje)