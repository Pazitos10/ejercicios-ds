def sumarnaturales():
    n = int(input("Ingrese un número natural N: "))
    total = 0

    for number in range(1, n + 1):
        total += number

    print(f"La suma de los primeros {n} numeros naturales es: {total}")


def divisibles():
    start = int(input("Ingrese el valor inicial del rango: "))
    end = int(input("Ingrese el valor final del rango: "))

    divisibles = []
    for number in range(start, end + 1):
        if number % 3 == 0:
            divisibles.append(number)

    print(f"Numeros divisibles por 3 entre {start} y {end}: {divisibles}")


def main():
    while True:
        print("Menu")
        print("a. Calcular la suma de los primeros N números naturales")
        print("b. Encontrar todos los números divisibles por 3 en un rango dado")
        print("c. Salir")

        option = input("Seleccione una opcion: ").strip().lower()

        match option:
            case "a":
                sumarnaturales()
            case "b":
                divisibles()
            case "c":
                print("Saliendo del programa")
                break
            case _:
                print("Opción no válida")


if __name__ == "__main__":
    main()