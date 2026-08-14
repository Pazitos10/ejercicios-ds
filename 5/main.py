def main():
    contrasena = input("Ingrese la contraseña: ")
    if len(contrasena) < 8:
        print("La contraseña es demasiado corta. Debe tener al menos 8 caracteres")
        return
    elif not any(c.isupper() for c in contrasena):
        print("La contraseña debe contener al menos una letra mayuscula")
        return
    elif not any(c.islower() for c in contrasena):
        print("La contraseña debe contener al menos una letra minúscula")
        return

    print("La contraseña es válida")
        


if main() == "__main__":
    main()