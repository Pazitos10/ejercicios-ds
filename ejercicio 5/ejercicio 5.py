def main():
    password = input("Ingrese su contraseña. Debe contener 8 caracteres o más, contiene al menos una letra mayúscula y al menos una minúscula: ")
    if not(validar(password)):
        print ("La contraseña no cumple con las condiciones básicas")
    else:
        print ("Contraseña correcta")
    
def validar (password):
    if len(password) < 8:
        return False
    tiene_mayuscula = any(c.isupper() for c in password)
    if not(tiene_mayuscula):
        return False
    tiene_minuscula = any(c.islower() for c in password)
    if not(tiene_minuscula):
            return False
    return True

if __name__ == "__main__":
    main()