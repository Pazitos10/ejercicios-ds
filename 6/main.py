
import os


PASS = "Admin1234"


def main():
    for i in range(3):
        contrasena = input("Ingrese la contraseña: ")
        if contrasena == PASS:
            print("La contraseña es correcta")
            os.exit(1)
        else:
            print("La contraseña es incorrecta")

    print("Se han agotado los intentos. Acceso denegado.")

if "__main__" == __name__:
    main()