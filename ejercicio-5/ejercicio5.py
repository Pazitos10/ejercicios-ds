def main():
    while True:
        contraseña = input("ingrese una contraseña: ")

        tiene_8 = len(contraseña) >= 8
        tiene_mayuscula = any(caracter.isupper() for caracter in contraseña)
        tiene_minuscula = any(caracter.islower() for caracter in contraseña)

        if tiene_8 and tiene_mayuscula and tiene_minuscula:
            print("la contraseña cumple con todos los requisitos.")
            break

        print("la contraseña no cumple con los requisitos:")

        if not tiene_8:
            print("- debe tener al menos 8 caracteres.")

        if not tiene_mayuscula:
            print("- debe contener al menos una letra mayuscula.")

        if not tiene_minuscula:
            print("- debe contener al menos una letra minuscula.")


if __name__ == "__main__":
    main()