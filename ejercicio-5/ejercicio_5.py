"""
Escriba un programa que solicite al usuario una
contraseña. Utilizar operadores lógicos y métodos de
strings (.isupper(), .islower(), len()) para verificar si
cumple con tres condiciones básicas:
    a. Tiene al menos 8 caracteres,
    b. Contiene al menos una letra mayúscula
    c. Al menos una minúscula.
Imprimir un mensaje adecuado al caso
"""

# Los errores estan representados en eventos, donde los valores de retorno indican (ordenado como en la consigna) cual ocurrio primero
# (No considera combinaciones) (Pense en hacerlo en binario empleando el concepto de codificacion, con cada "bit" siendo un tipo de error, pero no quiero imaginar la logica para mostrar el mensaje combinado)
# 0: Sin errores ; 1: Longitud insuficiente ; 2: Sin mayuscula ; 3: Sin minuscula   
def verificarCondiciones(contrasenia):
    tieneOchoCaracteres = len(contrasenia)>=8
    if not tieneOchoCaracteres:
        return 1 # Fallo rapido, no hace falta revisar mayusculas y minusculas si no cumple longitud
    tieneMayuscula=False # Inicializo booleanos para recorrido ("Con al menos uno, ya queda True")
    tieneMinuscula=False
    for car in contrasenia: # Recorrido de string entero 
        if car.isupper():
            tieneMayuscula=True
        elif  car.islower(): # Uso elif en vez de if porque "Si es mayuscula, obligatoriamente NO va a ser minuscula"
            tieneMinuscula=True
        # Si en algun punto se cumplen todas las condiciones, no es necesario seguir recorriendo el resto
        if tieneMinuscula and tieneMayuscula: 
            return 0
    # Alcanzar este punto del codigo implica que hubo uno de dos errores
    if not tieneMayuscula:
        return 2
    return 3 # Por descarte, el error va a ser el de no tener minusculas

def pedirCadena(msj):
    return str(input(msj))


while True: # Imitando funcionamiento de repetir/do...while
    contrasenia=pedirCadena("Ingresa tu contraseña para continuar: ")
    validez=verificarCondiciones(contrasenia)
    match validez:
        case 0:
            print("Contraseña guardada con exito")
            break
        case 1:
            print("Error: La contraseña debe tener al menos 8 caracteres")
        case 2:
            print("Error: La contraseña debe contener al menos 1 mayuscula")
        case 3:
            print("Error: La contraseña debe contener al menos 1 minuscula") 
x=input()

