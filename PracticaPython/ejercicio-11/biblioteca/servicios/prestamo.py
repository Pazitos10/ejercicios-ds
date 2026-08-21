from biblioteca.modelos.libro import Libro

def realizar_prestamo(libro):
    if libro.disponible:
        libro.disponible = False
        return f"El libro '{libro.titulo}' ha sido prestado a un usuario."
    else:
        return f"El libro '{libro.titulo}' no se encuentra disponible."

def realizar_devolucion(libro):
    if not libro.disponible:
        libro.disponible = True
        return f"El libro '{libro.titulo}' ha sido devuelto con éxito."
    else:
        return f"El libro '{libro.titulo}' ya figuraba como disponible en la biblioteca."

def consultar_disponibilidad(libro):
    if libro.disponible:
        return f"El libro '{libro.titulo}' se encuentra DISPONIBLE."
    else:
        return f"El libro '{libro.titulo}' se encuentra PRESTADO."