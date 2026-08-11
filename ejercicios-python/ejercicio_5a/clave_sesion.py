def main():
    contrasenia = "Admin1234"
    i=1

    while i <= 3:
        posible_clave = str(input("ingrese la contrasenia para ingresar\n"))
        if contrasenia == posible_clave:
            print("Hola esa es tu clave\n")
            break
        else:
            print("error, esa clave es incorrecta")
            print(f"pose {3-i} intentos\n")
            i+= 1
    if i>3:
        print("no sos el duenio vas a ser bloqueado")


if __name__ == "__main__":
    main()