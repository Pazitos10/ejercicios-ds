#Modifique el programa anterior para que muestre “¡Hola
#<arg 1>!”. Donde arg 1 proviene de la lista de
#argumentos al ejecutar el programa.
#Por ejemplo, al ejecutar: python ejercicio_2.py
#firulais. El programa mostrará “¡Hola Firulais!”. Utilice
#métodos de string para “capitalizar” el argumento
#recibido por parámetros.

import sys

def funcionCapitalizar(nombre):
    return nombre.capitalize()

if __name__ == "__main__":
    nombre = sys.argv[1]
    nombre_capitalizado = funcionCapitalizar(nombre)
    print(f"{nombre_capitalizado}")


