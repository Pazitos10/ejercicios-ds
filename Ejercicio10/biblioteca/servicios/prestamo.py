
from biblioteca.modelos.libro import Libro


def realizar_prestamo(libro: Libro) -> str:
    if libro.disponible:
        libro.disponible = False
        return f"Préstamo realizado con éxito: {libro.titulo}"
    return f"'{libro.titulo}' no se encuentra disponible."


def realizar_devolucion(libro: Libro) -> str:
    if not libro.disponible:
        libro.disponible = True
        return f"Devolución realizada con éxito: {libro.titulo}"
    return f"'{libro.titulo}' ya figuraba como disponible en la biblioteca."


def consultar_disponibilidad(libro: Libro) -> str:
    if libro.disponible:
        return f"'{libro.titulo}' está disponible para retirar."
    return f"'{libro.titulo}' está prestado en este momento."


if __name__ == "__main__":
    libro = Libro("libro", "nombre", "987-654-321")
    print(consultar_disponibilidad(libro))
    print(realizar_prestamo(libro))
    print(realizar_prestamo(libro))