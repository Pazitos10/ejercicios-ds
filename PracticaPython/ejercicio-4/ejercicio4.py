def convertir_a_fahrenheit(grados_c):
    fahrenheit = (grados_c * 9 / 5) + 32
    return fahrenheit

def convertir_a_celsius(grados_f):
    celsius = (grados_f - 32) * 5 / 9
    return celsius

if __name__ == "__main__":
    try:
        valor = float(input("Ingrese el valor numérico de la temperatura: "))
        
        escala = input("Ingrese la escala original (C para Celsius, F para Fahrenheit): ").upper()

        if escala == "C":
            resultado = convertir_a_fahrenheit(valor)
            print(f"\n{valor}°C equivalen a {resultado:.2f}°F")
            
        elif escala == "F":
            resultado = convertir_a_celsius(valor)
            print(f"\n{valor}°F equivalen a {resultado:.2f}°C")
            
        else:
            print("\nEscala no reconocida... Ingrese 'C' o 'F'.")

    except ValueError:
        print("\nIngrese un valor numérico válido.")