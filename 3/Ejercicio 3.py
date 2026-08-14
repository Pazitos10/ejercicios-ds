import sys

CostoPasaje = int(input("Ingrese el costo del pasaje: "))
CostoAlojamiento = int(input("Ingrese el costo del alojamiento: "))
CantidadNoches = int(input("Ingrese la cantidad de noches: "))
DineroDisponible = int(input("Ingrese el dinero disponible: "))

if DineroDisponible >= (CostoPasaje + (CostoAlojamiento * CantidadNoches)):
    print("El viaje es posible")
    print(f"Costo total del viaje: {CostoPasaje + (CostoAlojamiento * CantidadNoches)}")
    print(f"Dinero Disponible: {DineroDisponible}")
    print(f"Dinero restante: {DineroDisponible - (CostoPasaje + (CostoAlojamiento * CantidadNoches))}")
else:
    print("El viaje no es posible")
    print(f"Costo total del viaje: {CostoPasaje + (CostoAlojamiento * CantidadNoches)}")
    print(f"Dinero Disponible: {DineroDisponible}")
    print(f"Dinero faltante: {(CostoPasaje + (CostoAlojamiento * CantidadNoches)) - DineroDisponible}")

