
from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import (
    consultar_disponibilidad,
    realizar_devolucion,
    realizar_prestamo,
)


def main():
    libro = Libro("nombreLibro", "autorLibro", "123-456-789")

    print(libro)
    print(consultar_disponibilidad(libro))

    print(realizar_prestamo(libro))       
    print(realizar_prestamo(libro))       
    print(consultar_disponibilidad(libro))

    print(realizar_devolucion(libro))     
    print(realizar_devolucion(libro))     

    print(libro)


if __name__ == "__main__":
    main()