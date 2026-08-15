if __name__ == "__main__":
    opcion = input("Ingrese 1: para calcular la suma de los primeros N números naturales\nIngrese 2: para encontrar todos los números divisibles por 3")

    match opcion: 
        case 1:
            numero = input("Ingrese un numero para sumar los primeros N numeros naturales:")

        case 2:
            print("Ingrese un rango numerico")
            numero = input("Ingrese el primer valor")
            numero2 = input("Ingrese el segundo valor")
            if numero2 < numero:
                print("El primer valor debe ser menor al segundo")
            else: 
                print("completar...")