import sys

def main():
    costo_pasaje = input("Ingrese el costo estimado de un pasaje: ")
    costo_noche = input("Ingrese el costo estimado de una noche: ")
    cantidad = input("Ingrese la cantidad de noches: ")
    dinero = input("Ingrese el dinero del que dispone: ")
    esSuficiente = calcular(costo_pasaje,costo_noche,cantidad,dinero)
    print(f"¿Alcanza el dinero?: {esSuficiente}")
    
def calcular (costo_pasaje,costo_noche,cantidad,dinero):
    total = float(costo_noche) * float(cantidad) + float(costo_pasaje)
    if float(dinero) < total:
        return False
    else:
        return True

if __name__ == "__main__":
    main()