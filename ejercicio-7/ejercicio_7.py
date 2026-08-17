"""
Cree un programa que muestre un menú interactivo utilizando la estructura match.
    a. Calcular la suma de los primeros N números naturales (usando un for).
    b. Encontrar todos los números divisibles por 3 en un rango dado por el usuario. (Ver range())
    c. Salir.
"""

def ingresarEntero(msj):
    while True:
        valor=input(msj)
        try:
            valor=int(valor)
            return valor
        except:
            print("Ingresa un numero")

def calcularSuma():
    print("""
[Suma de naturales]""")
    num=0
    total=0
    while num <= 0: 
        num=ingresarEntero("Ingresa la cantidad de numeros naturales a sumar: ")
    for natural in range(num+1):
        total= total + natural
    print(f"""El total es de: {total}
""")
    return

def encontrarMultiplosTres():
    print("""
[Multiplos de 3 en rango]""")
    piso = ingresarEntero("Ingresa piso del rango: ")
    tope = piso
    while tope <= piso:
        tope= ingresarEntero("Ingresa tope del rango: ")
    print("Multiplos de 3 encontrados:")
    for num in range(piso,tope):
        if num%3==0:
            print(num,end=" ")
    print(""" 
""")

while True:
    opcion = ingresarEntero("""Ingresa la operacion a realizar: 
    1) Calcular la suma de los primeros N números naturales
    2) Encontrar todos los números divisibles por 3 en un rango dado
    0) Salir
""")
    match opcion:
        case 0:
            break
        case 1:
            calcularSuma()
        case 2:
            encontrarMultiplosTres()    
        case _:
            print("Error: Opcion no valida")
x=input("Saliendo...")