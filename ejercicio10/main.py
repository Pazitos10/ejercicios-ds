from biblioteca.modelos.libro import Libro
from servicios.prestamo import (realizar_prestamo, realizar_devolucion, consultar_disponibilidad)

libro = Libro("El Quijote", "Miguel de Cervantes", "1234567891234")
libro2 = Libro("Cien años de soledad", "Gabriel García Márquez", "9876543219876", False)
libro3 = Libro("1984", "George Orwell", "4567891234567", False)

consultar_disponibilidad(libro)
consultar_disponibilidad(libro2)
consultar_disponibilidad(libro3)

realizar_prestamo(libro)
realizar_prestamo(libro2)
realizar_prestamo(libro3)

realizar_devolucion(libro)
realizar_devolucion(libro2)
realizar_devolucion(libro3)

