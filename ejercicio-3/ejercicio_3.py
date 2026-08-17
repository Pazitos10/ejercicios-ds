"""
Escriba un programa que solicite al usuario:
a. El costo estimado de un pasaje,
b. El costo de alojamiento por noche,
c. La cantidad de noches que durara el viaje
d. El dinero disponible.

El programa debe calcular el costo total del viaje y determinar
(con un booleano) si el dinero disponible es suficiente.
Muestra un resumen formateado con los resultados
"""
def IngresarNumero(msj):
    while True:
        valor=input(msj)
        try:
            valor=float(valor)
            return valor
        except:
            print("Ingresa un numero")



costoPasaje=IngresarNumero("Ingresa el costo estimado de un pasaje: ")
costoNoche=IngresarNumero("Ingresa el costo de alojamiento por noche: ")
cantNoches=IngresarNumero("Ingresa la cantidad de noches que durara el viaje: ")
dinero=IngresarNumero("Ingresa el dinero disponible para el viaje: ")

costoEstadia = cantNoches * costoNoche
costoTotal = costoPasaje + costoEstadia
dineroRestante=(dinero - costoTotal)
dineroSuficiente =  dineroRestante >= 0

if dineroSuficiente:
    msj=f"El costo total del viaje es de ${costoTotal}, y el dinero restante es ${dineroRestante}"
else:
    msj=f"El dinero ingresado (${dinero}) es insuficiente para el costo total del viaje (${costoTotal})"
print(msj)
a=input()