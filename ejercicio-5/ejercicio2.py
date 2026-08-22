def inicioSesion(usr):
    CONTRASEÑA = "Admin1234"
    MAX_INTENTOS = 3
    
    intentos = 0
    exito = False
    
    while intentos < MAX_INTENTOS:
        con = input(f"Ingrese la contraseña (Intento {intentos + 1} de {MAX_INTENTOS}): ")
        intentos += 1
        
        if con == CONTRASEÑA:
            exito = True
            print(f"\nInicio de sesión exitoso. Bienvenido {usr}")
            break
        else:
            print("Contraseña incorrecta. Vuelva a intentarlo")

    if not exito:
        print("\nEl sistema se bloqueo")

if __name__ == "__main__":
    usuario = input("Ingrese el usuario: ")
    inicioSesion(usuario)