CONTRASENA_CORRECTA = "Admin1234"

def inicio_sesion():
    intentos = 0
    max_intentos = 3
    
    while intentos < max_intentos:
        contrasena_ingresada = input(f"Ingrese su contraseña: ")

        if contrasena_ingresada == CONTRASENA_CORRECTA:
            print("\nInicio de sesión exitoso.")
            return         
        else:
            intentos += 1
            intentos_restantes = max_intentos - intentos

            if intentos_restantes > 0:
                print(f"Contraseña incorrecta. Le quedan {intentos_restantes} intento(s).\n")
                
    print("\nHas agotado los 3 intentos permitidos")

if __name__ == "__main__":
    inicio_sesion()