#Escriba un programa que solicite al usuario una
#contraseña. Utilizar operadores lógicos y métodos de
#strings (.isupper(), .islower(), len()) para verificar si
#cumple con tres condiciones básicas:
#a. Tiene al menos 8 caracteres,
#b. Contiene al menos una letra mayúscula
#c. Al menos una minúscula.
#Imprimir un mensaje adecuado al caso.

if __name__ == "__main__":

    cumple = True
    while cumple:
        password = input("Ingrese una contraseña: \n")
        #comprueba que tiene al menos 8 caracteres
        cant_caract = len(password)
        if cant_caract >= 8:
            #comprueba que contenga al menos una mayusculas
            if(any(c.isupper() for c in password)):
                if(any(c.islower() for c in password)): 
                    print("La contraseña es válida")
                    cumple = False
                else:
                    print("La contraseña no es válida. Debe contener al menos una letra minúscula.")
            else:
                print("La contraseña no es válida. Debe contenet al menos una leta mayúscula.")
        else:
            print("La contraseña no es válida. Debe contener al menos 8 caracteres.")