def sumar_numeros(n):
    suma = 0
    for i in range(1, n + 1):
        suma += i
    return suma

def buscar_divisibles_por_3(inicio, fin):
    divisibles = []
    for num in range(inicio, fin + 1):
        if num % 3 == 0:
            divisibles.append(num)
    return divisibles

def menu():
    while True:
        print("1 - Calcular la suma de los primeros N números naturales")
        print("2 - Encontrar números divisibles por 3 en un rango")
        print("3 - Salir")
        
        opcion = input("\nSeleccione una opción (1-3): ").strip()
        
        match opcion:
            case "1":
                try:
                    n = int(input("\nIngrese el número N: "))
                    if n > 0:
                        resultado = sumar_numeros(n)
                        print(f"La suma de los primeros {n} números naturales es: {resultado}")
                    else:
                        print("Debe ingresar un número natural (mayor a 0).")
                except ValueError:
                    print("Ingrese un número entero válido.")
                    
            case "2":
                try:
                    inicio = int(input("\nIngrese el número de inicio del rango: "))
                    fin = int(input("Ingrese el número de fin del rango: "))
                    
                    if inicio <= fin:
                        resultado = buscar_divisibles_por_3(inicio, fin)
                        print(f"Los números divisibles por 3 en ese rango son: {resultado}")
                    else:
                        print("El inicio debe ser menor o igual al fin del rango.")
                except ValueError:
                    print("Ingrese números enteros válidos.")
                    
            case "3":
                print("\nSaliendo del programa...")
                break                 
            case _: 
                print("\nLa opción no es valida. Por favor, ingrese 1, 2 o 3.")

if __name__ == "__main__":
    menu()