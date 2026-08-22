from biblioteca.modelos.libro import Libro

def realizar_prestamo(libro):
    if libro.disponible:
        libro.disponible = False
        print("El prestamo tuvo exito")
    else:
        print("El libro no se encuentra disponible")

def realizar_devolucion(libro):
    if libro.disponible:
        print("El libro se encuentra disponible en la biblioteca")
    else:
        libro.disponible = True
        print("El libro fue devuelto con exito")

def consultar_disponibilidad(libro):
    if libro.disponible:
        print(f"El libro {libro.titulo} se encuentra disponible")
    else:
        print(f"El libro {libro.titulo} no se encuentra disponible")
        