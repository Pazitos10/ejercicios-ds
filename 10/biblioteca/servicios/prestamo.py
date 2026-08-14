from ..modelos.libro import Libro

def prestar_libro(libro: Libro):
    if libro.disponible:
        print(f"El libro '{libro.titulo}' ha sido prestado")
        libro.disponible = False
    else:
        print(f"El libro '{libro.titulo}' no esta disponible para prestar")

def devolver_libro(libro: Libro):
    if not libro.disponible:
        libro.disponible = True
        print(f"El libro '{libro.titulo}' ha sido devuelto")
    else:
        print(f"El libro '{libro.titulo}' ya estaba disponible")

def consultar_disponibilidad(libro: Libro):
    estado = 'disponible' if libro.disponible else 'no disponible'
    return f"El libro '{libro.titulo}' está {estado} para prestar"