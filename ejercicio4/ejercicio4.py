#Escriba un programa que permita hacer la conversión de
#valores de temperatura entre Celsius y Fahrenheit. Se
#debe solicitar al usuario que ingrese un valor numérico y
#la escala original.
#El programa deberá mostrar por pantalla el valor
#convertido incluyendo la escala final. Ver input().
#Construya dos funciones, una para convertir datos a
#escala Celsius y otra para convertir los datos a escala
#Fahrenheit.


def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


if __name__ == "__main__":
    valor = float (input("ingrese el valor de temperatura: "))
    escala = input ("ingrese la escala original (C para Celsius, F para farenheit): ").upper()

    if escala == "C":
        resultado = celsius_a_fahrenheit(valor)
        print(f"{valor}°C es igual a {resultado:.2f}°F")
    elif escala == "F":
        resultado = fahrenheit_a_celsius(valor)
        print(f"{valor}°F es igual a {resultado:.2f}°C")
    else:
        print("Escala no válida. Por favor ingrese 'C' para Celsius o 'F' para Fahrenheit.")
