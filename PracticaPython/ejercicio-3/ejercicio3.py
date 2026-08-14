def calcular_costo_viaje(pasaje, alojamiento, noches, dinero):
    costo_total = pasaje + (alojamiento * noches)
    
    alcanza_el_dinero = dinero >= costo_total
    
    return costo_total, alcanza_el_dinero

if __name__ == "__main__":
    try:
        costoPasaje = float(input("Ingrese costo estimado de un pasaje: "))
        costoAlojamiento = float(input("Ingrese costo alojamiento por noche: "))
        cantNoches = float(input("Ingrese la cantidad de noches que durara el viaje: "))
        cantDinero = float(input("Ingrese la cantidad de dinero disponible: "))

        costo_viaje, es_suficiente = calcular_costo_viaje(costoPasaje, costoAlojamiento, cantNoches, cantDinero)

        print(f"\nEl costo total del viaje será: ${costo_viaje}")
        print(f"¿El dinero es suficiente?: {es_suficiente}")
    except ValueError:
        print("\nIngrese un numero valido.")




