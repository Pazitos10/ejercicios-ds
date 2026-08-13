from ..modelos.libro import Libro


def realizar_prestamo(libro):
    if libro.disponible:
        libro.disponible = False
        return f"prestamo realizado correctamente: {libro.titulo}"

    return f"el libro {libro.titulo} no se encuentra disponible."


def realizar_devolucion(libro):
    if not libro.disponible:
        libro.disponible = True
        return f"devolucion realizada correctamente: {libro.titulo}"

    return f"el libro {libro.titulo} ya figuraba como disponible."


def consultar_disponibilidad(libro):
    if libro.disponible:
        return f"el libro {libro.titulo} esta disponible."

    return f"el libro {libro.titulo} no esta disponible."