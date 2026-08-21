def verificar_contrasena(contrasena):
    tiene_mayuscula = False
    tiene_minuscula = False
    longitud = len(contrasena) >= 8

    for caracter in contrasena:
        if caracter.isupper():
            tiene_mayuscula = True
        elif caracter.islower():
            tiene_minuscula = True
        if tiene_mayuscula and tiene_minuscula:
            break

    es_valida = longitud and tiene_mayuscula and tiene_minuscula
    return es_valida

if __name__ == "__main__":
    contrasena = input("Ingrese una nueva contraseña: ")
    
    if verificar_contrasena(contrasena):
        print("\nLa contraseña es segura y cumple con los requisitos.")
    else:
        print("\nLa contraseña es débil. Debe tener al menos 8 caracteres, incluir una mayúscula y una minúscula")
