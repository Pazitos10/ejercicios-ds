import sys

def calcularViaje():
    costoPasaje = float(input("Ingrese el costo del pasaje: "))
    costoAlojamiento = float(input("Ingrese el costo de alojamiento por noche: "))
    cantNoches = int(input("Ingrese la cantidad de noches que durará el viaje: "))
    dinero = float(input("Ingrese el dinero disponible: "))
    
    costoTotal: float = costoPasaje + (costoAlojamiento * cantNoches)
    esSuficiente = dinero >= costoTotal
    
    print(f"\nCosto total estimado del viaje: {costoTotal:.2f}")
    print(f"Dinero disponible: {dinero:.2f}")
    if esSuficiente:
        print("El dinero es suficiente")
    else:
        print("El dinero no es suficiente")


if __name__ == "__main__":
    calcularViaje()