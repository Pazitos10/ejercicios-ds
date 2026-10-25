def constraseniaUsuario (contrasenia):
    if len(contrasenia) < 8 :
        return "la contraseña debe tener al menos 8 caracteres"
    if not any(char.isdigit() for char in contrasenia): # Si ningun caracter es digito al recorrer el arreglo (for char in contrasenia), entonces da error
        return "la contraseña debe contener al menos un número"
    if not any(char.issupper() for char in contrasenia):
        return "la contraseña debe contener al menos una letra mayúscula"
    if not any(char.islower() for char in contrasenia):
        return "la contraseña debe contener al menos una letra minúscula"
    else:
        return "la contraseña es válida"

if __name__ == "__main__":
    contrasenia = input("Ingrese su contraseña: ")
    resultado = constraseniaUsuario(contrasenia)
    print(f"Su contrasenia ingresada es: {resultado}")

