from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import realizar_prestamo, realizar_devolucion, consultar_disponibilidad

if __name__ == "__main__":
    l1 = Libro("gatito", "juan", "algo")
    l2 = Libro("prueba", "pepe", "algo")
    
    consultar_disponibilidad(l1)
    realizar_prestamo(l1)
    consultar_disponibilidad(l1)
    realizar_devolucion(l1)
    consultar_disponibilidad(l1)
    print()
    consultar_disponibilidad(l2)
    realizar_devolucion(l2)
    consultar_disponibilidad(l2)
    realizar_prestamo(l2)
    consultar_disponibilidad(l2)
    realizar_prestamo(l2)
    consultar_disponibilidad(l2)