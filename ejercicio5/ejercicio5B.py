PASS_CORRECTA = "Admin123"
MAX_INTENTOS = 3


if __name__ == "__main__":

    intentos = 0
    while ( intentos <= MAX_INTENTOS):
        contrasenia = input("Ingrese su contraseña: ")
        if (contrasenia == PASS_CORRECTA):
            print("Contraseña correcta. Inicio de sesion exitoso.")
        else:
            intentos += 1
            print(f"Contraseña incorrecta. Intento {intentos} de {MAX_INTENTOS}.")
            if (intentos == MAX_INTENTOS):
                print("Se ha alcanzado el número máximo de intentos. Acceso denegado.")
                break # Con este sale de los bucles


  