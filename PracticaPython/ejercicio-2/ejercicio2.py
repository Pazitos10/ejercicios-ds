import sys

def imprimir_saludo(argumento):
    print("Hola " + argumento.capitalize() + "!")

if __name__ == "__main__":
    argumento = sys.argv[1]
    imprimir_saludo(argumento)