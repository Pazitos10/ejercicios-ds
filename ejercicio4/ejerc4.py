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
    valor = int(input("Ingrese un valor numérico: \n"))
    escala = input("Ingrese la escala original (C para Celsius, F para Fahrenheit): \n")

    print("Valor ingresado:", valor, "Escala original:", escala)

    if escala == "C":
        valor_convertido = celsius_a_fahrenheit(valor)
        escala_final = "F"
    elif escala == "F":
        valor_convertido = fahrenheit_a_celsius(valor)
        escala_final = "C"
    else:
        print("Escala no válida. Por favor, ingrese 'C' para Celsius o 'F' para Fahrenheit.")
        exit()

    print("Valor convertido:", valor_convertido, "Escala final:", escala_final)