from biblioteca.modelos.libro import Libro 
from biblioteca.servicios.prestamo import (prestamo, devolucion, consultar_disp) 

libro = Libro("Orgullo y prejucio", "Jane Austen", 1111)
consultar_disp(libro)

prestamo(libro)
consultar_disp(libro)

devolucion(libro)
consultar_disp(libro)
