def main():
    while True:
        print("\n--- menu ---")
        print("1. sumar los primeros N numeros naturales")
        print("2. encontrar numeros divisibles por 3")
        print("3. salir")

        opcion = input("seleccione una opcion: ")
        match opcion:
            case "1":
                while True:
                    try:
                        n = int(input("ingrese el valor de N: "))
                        if n < 0:
                            print("ingrese un numero natural.")
                            continue
                        break
                    except ValueError:
                        print("valor invalido, ingrese un numero entero.")
                suma = 0
                for numero in range(1, n + 1):
                    suma += numero
                print(f"la suma de los primeros {n} numeros naturales es: {suma}")

            case "2":
                while True:
                    try:
                        inicio = int(input("ingrese el inicio del rango: "))
                        fin = int(input("ingrese el final del rango: "))
                        if inicio > fin:
                            print("el inicio debe ser menor o igual que el final.")
                            continue
                        break
                    except ValueError:
                        print("valor invalido, ingrese numeros enteros.")
                divisibles = []
                for numero in range(inicio, fin + 1):
                    if numero % 3 == 0:
                        divisibles.append(numero)
                if divisibles:
                    print(f"numeros divisibles por 3: {divisibles}")
                else:
                    print("no hay numeros divisibles por 3 en el rango.")
                    
            case "3":
                print("programa finalizado.")
                break
            case _:
                print("opcion invalida, seleccione 1, 2 o 3.")


if __name__ == "__main__":
    main()