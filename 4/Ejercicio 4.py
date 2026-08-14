import sys

__CelsiusAFahrenheit__ = lambda c: (c * 9/5) + 32
__FahrenheitACelsius__ = lambda f: (f - 32) * 5/9

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python Ejercicio 4.py <temperatura> <unidad>")
        print("Unidad: C para Celsius, F para Fahrenheit")
        sys.exit(1)

    temperatura = float(sys.argv[1])
    unidad = sys.argv[2].upper()

    if unidad == "C":
        resultado = __CelsiusAFahrenheit__(temperatura)
        print(f"{temperatura}°C son {resultado}°F")
    elif unidad == "F":
        resultado = __FahrenheitACelsius__(temperatura)
        print(f"{temperatura}°F son {resultado}°C")
    else:
        print("Unidad no válida. Use 'C' para Celsius o 'F' para Fahrenheit.")
        sys.exit(1)
        