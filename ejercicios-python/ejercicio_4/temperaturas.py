def main():

    valor_inicial = float(input("ingrese un valor numerico para convertir:\n"))
    escala_original = input("¿Cuál es la escala del número ingresado? (C/F):\n").upper()

    match escala_original:
        case "C":
            Fahrenheit(valor_inicial)
        case "F":
            Celsius(valor_inicial)
        case _:
            print("valor invalido")



def Celsius(valor):
    valor_final_C = (valor - 32) * (5/9)
    print(f"\nsu valor en celsius es {valor_final_C}")

def Fahrenheit (valor):
    valor_final_F = (valor * (9/5)) + 32
    print(f"\nsu valor en Fahrenheit es {valor_final_F}")

if __name__ == "__main__":
    main()