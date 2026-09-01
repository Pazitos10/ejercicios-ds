CONTRASENA = "Admin1234"
intento = 0

user = input("Ingrese el nombre de usuario: ")
while(intento < 3):
    password = input("Ingrese la contraseña: ")
    intento += 1

    if(CONTRASENA == password):
        print("Exito")
        break
    else:
        print("Contraseña incorrecta")

if(intento == 3):
    print("Usuario bloqueado. Utilizo los 3 intentos")
