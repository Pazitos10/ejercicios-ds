def suma_naturales(n):
    suma = 0
    for i in range(1, n+1):
        suma += i

    print(f"El resultado de la suma es: {suma}")

def numeros_divisibles(inicio, fin):
    for i in range(inicio, fin+1):
        if(i % 3 == 0):
            print(i)

while(1):
    print("MENU")
    print("1. Calcular la suma de los primeros N números naturales.")
    print("2. Encontrar todos los números divisibles por 3 en un rango.")
    print("3. Salir")
    opcion = input("Ingrese una opcion: ")

    match opcion:
        case "1":
            n = int(input("Ingrese un valor: "))
            suma_naturales(n)

        case "2":
            inicio = int(input("Ingrese el inicio del rango: "))
            fin = int(input("Ingrese el final del rango: "))
            numeros_divisibles(inicio, fin)

        case "3":
            print("Fin")
            break

        case _:
            print("Opcion no valida")
