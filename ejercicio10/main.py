from biblioteca.modelos.libro import Libro
import servicios.prestamo as servicio

libro = Libro("El Quijote", "Miguel de Cervantes", "1234567891234")
libro2 = Libro("Cien años de soledad", "Gabriel García Márquez", "9876543219876", False)
libro3 = Libro("1984", "George Orwell", "4567891234567", False)

servicio.consultar_disponibilidad(libro)
servicio.consultar_disponibilidad(libro2)
servicio.consultar_disponibilidad(libro3)

servicio.realizar_prestamo(libro)
servicio.realizar_prestamo(libro2)
servicio.realizar_prestamo(libro3)

servicio.realizar_devolucion(libro)
servicio.realizar_devolucion(libro2)
servicio.realizar_devolucion(libro3)

