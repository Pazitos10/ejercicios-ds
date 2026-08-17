"""
Escriba un programa que simule un inicio de sesión.
Definir una contraseña correcta en una constante (ej.
"Admin1234").
    a. Permitir al usuario intentar ingresarla un máximo de 3 veces usando un bucle while.
    b. Si acierta, muestra un mensaje de éxito y termina.
    c. Si agota los intentos, muestra un mensaje de bloqueo y finaliza el programa
"""

CONTRASENIA_VALIDA="Admin1234"

def pedirCadena(msj):
    return str(input(msj))

intentos=0
exito=False
while intentos < 3 and not exito:
    contrasenia=pedirCadena("Ingrese su contraseña para continuar: ")
    if contrasenia==CONTRASENIA_VALIDA:
        exito=True
    intentos += 1
if exito:
    print("Sesion iniciada con exito")
else:
    print("[INTENTOS AGOTADOS. SISTEMA BLOQUEADO]")
x=input()