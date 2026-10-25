def main():

    valor=str(input("que desea hacer \n(a).calcular la suma de numeros naturales\n(b).encontrar todos los nros divisibles por 3 en un rango\n(c).salir\n")).lower()

    match valor:
        case "a":
            sumatoria()
        case "b":
            divisibles_3()
        case "c":
            print("chau")
        case _:
            print("opcion invalida")
            
def sumatoria():
    n=int(input("ingrese el numero al cual quiere conocer su sumatoria\n"))
    i=0
    total = 0
    negativo = False

    if (n<0):
        n = n*(-1)
        negativo = True   

    for i in range(n + 1):
        total = total + i

    if negativo:
        i = i*(-1)
        n = n*(-1)

    print(f"la sumatoria desde 0 a {n} es igual a: {total}\n")

def divisibles_3():
    n = int(input("ingrese el maximo valor al que quiera buscar los nros divisibles por 3\n"))

    for i in range(3,n,3):
        print(i)
    if not (n % 3):
        print(n)


if __name__ == "__main__":
    main()