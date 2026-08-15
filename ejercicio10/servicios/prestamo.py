#contiene las funciones para gestionar los prestamos
#Realizar prestamo
#Realizar devolución
#Consultar disponibilidad

def realizar_prestamo(libro):
    if libro.disponible==False:
        print("El libro no se encuentra disponible.")
    else:
        libro.disponible=False
        print("El prestamo se ha realizado.")

def realizar_devolucion(libro):
    if libro.disponible==True:
        print("El libro no esta marcado como prestado.")
    else: 
        libro.disponible=True
        print("La devolución se ha registrado.")

def consultar_disponibilidad(libro):
    if libro.disponible==True:
        print("El libro se encuentra disponible.")
    else:
        print("El libro no se encuentra disponible.")
    

