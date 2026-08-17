from ..modelos.libro import Libro

def realizarPrestamo(libro):
    if libro.disponible==False:
        print("Error: El libro solicitado no se encuentra disponible")
    else:
        libro.disponible=False
        print("Prestamo realizado con exito")

def realizarDevolucion(libro):
    if libro.disponible==False:
        libro.disponible=True
        print("Devolucion realizada con exito")
    else:
        print("Error: El libro ya se encuentra disponible en la biblioteca")

def consultarDisponibilidad(libro):
    if libro.disponible==True:
        mensaje="se encuentra disponible!"
    else:
        mensaje="no se encuentra disponible en este momento"
    print (f"El libro '{libro.titulo}' de {libro.autor} {mensaje}")