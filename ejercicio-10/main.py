from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import (
    realizar_prestamo,
    realizar_devolucion,
    consultar_disponibilidad
)


def main():
    libro = Libro("1984", "George Orwell", "123456")

    print(consultar_disponibilidad(libro))
    print(realizar_prestamo(libro))
    print(consultar_disponibilidad(libro))
    print(realizar_prestamo(libro))
    print(realizar_devolucion(libro))
    print(consultar_disponibilidad(libro))
    print(realizar_devolucion(libro))


if __name__ == "__main__":
    main()