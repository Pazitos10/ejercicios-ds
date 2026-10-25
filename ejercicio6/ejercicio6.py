def menu ():
    print("Menu: ")
    print ("1. Calcular la suma los primeros N numeros naturales")
    print("2. Encontrar todos los numeros divibles por 3 en el rango dado")
    print("3. Salir del menu")
    opcion = input("Ingrese una opción (1, 2 o 3): ")
    return opcion

def sumaNumerosNaturales(n):
    suma = 0
    while n > 0:
        suma = suma + n
        n = n - 1
    return suma

def numerosDivisiblesPor3(inicio, fin):
    numeros_divisibles = []
    for numero in range (inicio, fin + 1):
        if numero % 3 == 0:
            numeros_divisibles.append(numero)
    return numeros_divisibles

if __name__ == "__main__":
    while True:
        opcion = menu()
        match opcion: 
            case 1: 
                n = int(input("Ingrese un número natural: "))
                resultado = sumaNumerosNaturales(n)
                print(f"La suma de los primeros {n} números naturales es: {resultado}")
            case 2:
                inicio = int(input("Ingrese el número de inicio del rango: "))
                fin = int(input("Ingrese el número de fin del rango: "))
                resultado = numerosDivisiblesPor3(inicio, fin)
                print(f"Los números divisibles por 3 en el rango de {inicio} a {fin} son: {resultado}")
            case 3:
                print("Saliendo del menú...")
                break 
        
