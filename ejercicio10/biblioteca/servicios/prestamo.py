from biblioteca.modelos.libro import libro

def realizarPrestamo (libro):

    if libro.disponible:
        libro.disponible = False
        print("Exito")
    else:
        print("El libro se encuentra prestado. Intente la proxima")

def realizarDevolucion(libro):
    
    if not libro.disponible:
        libro.disponible = True
        print("exito")
    else:
        print("Ya se encuentra disponible")

def consultaDisponible(libro):

    if libro.disponible:
        print("El libro se encuentra disponible para pedir prestado")
    else:
        print("El libro no se encuentra disponible para poder tomar prestado")










    
        