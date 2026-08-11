
if __name__ == "__main__":
    PASSWORD = "Admin1234"
    intentos = 0
    print("Tiene hasta 3 intentos para iniciar sesión ")
    while intentos < 3:
        pass_ingresada=input("Ingrese la contraseña: ")
        intentos += 1

        if pass_ingresada == PASSWORD:
            print("Contraseña correcta. Iniciando sesión...")
            intentos = 3
        else:
            print("Contraseña incorrecta.")
            if intentos == 3: 
                print("Se agotaron los intentos. ")