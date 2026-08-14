def calcularcosto():
    costo_estimado = float(input("Ingrese el costo estimado del pasaje: "))
    costo_alojamiento = float(input("Ingrese el costo de alojamiento por noche: "))
    cantidad_noches = int(input("Ingrese la cantidad de noches que durará el viaje: "))
    dinero_disponible = float(input("Ingrese el dinero disponible: "))

    costo_total = costo_estimado + (costo_alojamiento * cantidad_noches)
    es_suficiente = dinero_disponible >= costo_total

    print("\nResumen del viaje")
    print(f"Costo estimado del pasaje: {costo_estimado:.2f}")
    print(f"Costo de alojamiento por noche: {costo_alojamiento:.2f}")
    print(f"Cantidad de noches: {cantidad_noches}")
    print(f"Dinero disponible: {dinero_disponible:.2f}")
    print(f"Costo total del viaje: {costo_total:.2f}")
    print(f"¿El dinero disponible es suficiente?: {es_suficiente}")


if __name__ == "__main__":
    calcularcosto()
