def main():
    clave = input("ingrese su contrasenia\n")
    
    if len(clave) >= 8:
        i = 0
        tiene_mayus = False
        tiene_minus = False

        while i < len(clave):

            if clave[i].isupper():
                tiene_mayus = True
            elif clave[i].islower():
                tiene_minus = True
            
            i += 1 
    
        if tiene_mayus and tiene_minus:
            print(f"su clave: {clave} es segura\n")
        elif not tiene_mayus:
            print("su clave insegura, agregue una mayuscula\n")
        elif not tiene_minus:
            print("su clave insegura agregue una minusculas\n")
            
    else:
        print(f"clave insegura su contrasenia es de {len(clave)} caracteres, minimo de 8\n")

if __name__ == "__main__":
    main()