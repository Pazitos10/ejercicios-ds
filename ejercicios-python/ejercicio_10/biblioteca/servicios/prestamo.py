from biblioteca.modelos.libro import Libro

def consultar_disponibilidad(Libro):

    return Libro.disponible 

def realizar_prestamo(Libro):

    if consultar_disponibilidad(Libro):
        Libro.disponibilidad = False
        print(f"pudiste prestar el libro : {Libro.titulo} ")
    else:
        print(f"no pudiste prestar el libro : {Libro.titulo} ")
    
def realizar_devolucion(Libro):
    if not consultar_disponibilidad(Libro):
        Libro.disponibilidad = True
        print(f"pudiste devolver el libro : {Libro.titulo} ")
    else:
        print(f"el libro : {Libro.titulo} no esta en prestamo")