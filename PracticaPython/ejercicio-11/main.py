from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import realizar_prestamo, realizar_devolucion, consultar_disponibilidad

if __name__ == "__main__":
    mi_libro = Libro("El Aleph", "Jorge Luis Borges", "978-9875666471")

    print("ESTADO INICIAL")
    print(consultar_disponibilidad(mi_libro))

    print("\nCASO: PRÉSTAMO EXITOSO")
    print(realizar_prestamo(mi_libro))
    print(consultar_disponibilidad(mi_libro))

    print("\nCASO: INTENTAR PRESTAR UN LIBRO YA PRESTADO")
    print(realizar_prestamo(mi_libro))

    print("\nCASO: DEVOLUCIÓN EXITOSA")
    print(realizar_devolucion(mi_libro))
    print(consultar_disponibilidad(mi_libro))

    print("\nCASO: INTENTAR DEVOLVER UN LIBRO YA DISPONIBLE")
    print(realizar_devolucion(mi_libro))