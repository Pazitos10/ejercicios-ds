#conversion de Celsius a Fahrenheit
def conversion_fahrenheit(celsius):
    #(0 °C × 9/5) + 32 = 32 °F  
    return (float(celsius) * 9/5) + 32

#conversión de Fahrenheit a Celsius
def conversion_celsius(fahrenheit):
    #(32 °F − 32) × 5/9 = 0 °C
    return (float(fahrenheit) - 32) * 5/9

valor = input("Ingrese un valor numérico (temperatura): ")
escala = input("Ingrese la escala - 1: Celsius - 2: Fahrenheit  ")

if(escala == "1"):
    temperatura = conversion_fahrenheit(valor)
    print(f"{valor} °C = {temperatura} °F - Escala: Celsius a Fahrenheit")

elif(escala == "2"):
    temperatura = conversion_celsius(valor)
    print(f"{valor} °F = {temperatura} °C - Escala: Fahrenheit a Celsius")

else:
    print("Ingreso un numero distinto. Escala no valida")
