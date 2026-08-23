def main():
    contraseña = "Admin"
    intentos = 0
    while intentos < 3:
        password = input("Ingrese su contraseña")
        if (contraseña == password):
            print ("Contraseña correcta")
            break
        else:
            print ("Contraseña incorrecta")
            intentos +=1
    if (intentos == 3):
        print ("Demasiados intentos")
        
if __name__ == "__main__":
    main()