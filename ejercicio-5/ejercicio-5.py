password = input("Ingrese una contraseña: ")

if(len(password) < 8):
    print("Debe contener al menos 8 caracteres")
else:
    mayuscula = False
    minuscula = False

    for letra in password: 
        if(letra.isupper()):
            mayuscula = True
        elif(letra.islower()):
            minuscula = True

    if(mayuscula == True and minuscula == True):
        print("Formato correcto")
    elif(mayuscula == False):
        print("Debe contener al menos una letra mayúscula")
    else:
        print("Debe contener al menos una letra minúscula")
