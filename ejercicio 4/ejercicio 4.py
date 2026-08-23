def main():
    temperatura = float(input("Ingrese la temperatura a convertir: "))
    escala = input("Ingrese la escala original de la temperatura ingresada: ").upper()
    match escala:
        case 'C':
            calcular_fahrenheit(temperatura)
        case 'F':
            calcular_celcius(temperatura)
        case _:
            print("No se reconoce la escala ingresada")
            
def calcular_fahrenheit (temperatura):
    temperatura = temperatura * 1.8 + 32
    print(f"La temperatura convertida a Fahrenheit es de: {temperatura:>10,.2f}")

def calcular_celcius (temperatura):
    temperatura = temperatura - 32
    temperatura = temperatura / 1.8
    print(f"La temperatura convertida a Celcius es de: {temperatura:>10,.2f}")

    
if __name__ == "__main__":
    main()