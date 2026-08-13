CONTRASENA_CORRECTA = "Admin1234"


def main():
    intentos = 0
    max_intentos = 3

    while intentos < max_intentos:
        contraseña = input("ingrese la contraseña: ")
        intentos += 1

        if contraseña == CONTRASENA_CORRECTA:
            print("inicio de sesion exitoso.")
            return

        print("contraseña incorrecta.")

    print("se agotaron los intentos. usuario bloqueado.")


if __name__ == "__main__":
    main()