#3. Escriba un programa que solicite al usuario:
#a. El costo estimado de un pasaje,
#b. El costo de alojamiento por noche,
#c. La cantidad de noches que durará el viaje
#d. El dinero disponible.
#El programa debe calcular el costo total del viaje y determinar
#(con un booleano) si el dinero disponible es suficiente.
#Muestra un resumen formateado con los resultados. Ver
#input() y f-strings


def calcular_costo_total(pasaje, alojamiento, noches):
    return pasaje + (alojamiento * noches)

if __name__ == "__main__":
    pasaje = float(input("Ingrese el costo estimado del pasaje: "))
    alojamiento = float(input("Ingrese el costo de alojamiento por noche: "))
    noches = int(input("Ingrese la cantidad de noches que durará el viaje: "))
    print (f"El costo total del viaje es: {calcular_costo_total(pasaje, alojamiento, noches)}")