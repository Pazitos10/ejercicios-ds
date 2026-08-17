"""
Escriba un programa que permita hacer la conversion de
valores de temperatura entre Celsius y Fahrenheit. Se
debe solicitar al usuario que ingrese un valor numerico y
la escala original.
El programa debera mostrar por pantalla el valor
convertido incluyendo la escala final. Ver input().
Construya dos funciones, una para convertir datos a
escala Celsius y otra para convertir los datos a escala
Fahrenheit.
"""

def CelsiusAFahrenheit(valor):
    valorFahrenheit = (valor * 1.8) + 32
    return valorFahrenheit

def FahrenheitACelsius(valor):
    valorCelsius = (valor - 32) / 1.8
    return valorCelsius

def IngresarNumero(msj):
    while True:
        valor=input(msj)
        try:
            valor=float(valor)
            return valor
        except:
            print("Ingresa un numero")

temp = IngresarNumero("Ingresa la temperatura (C°) que desea convertir: ")
temp = CelsiusAFahrenheit(temp)
print(f"Resultado de la conversion (C° -> F°) es de F°{temp}")
x=input()
