def menu():
    opcion = ""
    
    while opcion != "c":
        print("\n --Menu--")
        print("a. Calcular la suma de los primeros N números naturales")
        print("b. Encontrar números divisibles por 3 en un rango")
        print("c. Salir")

        opcion = input("Seleccione una opcion (a, b o c): ").lower()
        
        match opcion:
            case "a":
                while True:
                    n = int(input("Ingrese un número natural para sumar: "))
                    if n > 0:
                        break
                    print("Debe ingresar un numero natural")
                suma = 0
                for i in range(1, n+1):
                    suma += i
                print(f"La suma de los primeros {n} números naturales es: {suma}")
            
            case "b":
                while True:
                    inicio = int(input("Ingrese el inicio del rango: "))
                    fin = int(input("Ingrese el final del rango: "))

                    if fin < 3:
                        print("El final del rango debe ser mayor o igual a 3\n")
                    elif inicio > fin:
                        print("El inicio debe ser menor o igual al final\n")
                    else:
                        break

                print(f"Los números divisibles por 3 entre {inicio} y {fin} son: ")
                for num in range(inicio, fin + 1):
                    if num % 3 == 0:
                        print(f"El {num}")
            
            case "c":
                print("Saliendo")
                
            case _:
                print("Ingrese una opcion valida")
            
if __name__ == "__main__":
    menu()