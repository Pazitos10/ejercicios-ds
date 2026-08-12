def validarContraseña():
    contraseña = input("Ingrese la contraseña: ")
    if len(contraseña) < 8:
        print("La contraseña debe tener 8 o más caracteres")
        return
    
    mayus = False
    minus = False
    
    for c in contraseña:
        if c.isupper():
            mayus = True
        if c.islower():
            minus = True
    
    if not mayus:
        print("La contraseña debe contener al menos una mayúscula")
        return
    if not minus:
        print("La contraseña debe contener al menos una minuscula")
        return
    
    print("La contraseña es correcta")

if __name__ == "__main__":
    validarContraseña()