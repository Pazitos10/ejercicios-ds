pasaje = input("Ingrese el costo estimado de un pasaje: ")
alojamiento = input("Ingrese el costo de alojamiento por noche: ")
noches = input("Ingrese la cantidad de noches que durará el viaje: ")
dinero = input("Ingrese el dinero disponible: ")

#calcular costo total del viaje
costo_total = float(pasaje) + (float(alojamiento) * int(noches))

#determinar dinero suficiente
if(float(dinero) >= costo_total):
    dinero_suficiente = True

print(f"Pasaje: ${pasaje} - Alojamiento: ${alojamiento} - Noches: {noches} - Dinero disponible: ${dinero}")
print(f"Costo total del viaje: ${costo_total}")
print(f"El dinero es suficiente: {dinero_suficiente}")

