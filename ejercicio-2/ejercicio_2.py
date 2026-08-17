import argparse
parser=argparse.ArgumentParser("description= Script para saludar a un nombre dado por parametro")
parser.add_argument("--arg1")
args=parser.parse_args()
argumento1=args.arg1

argumento1=argumento1.capitalize()
mensaje=f"Hola {argumento1}!"
print(mensaje)
x=input()