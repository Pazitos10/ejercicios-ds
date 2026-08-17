from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import realizarDevolucion,realizarPrestamo,consultarDisponibilidad

print("[Funcionamiento normal]")
l1=Libro("Titulo","Autor",1)
realizarPrestamo(l1)
consultarDisponibilidad(l1)
realizarDevolucion(l1)
consultarDisponibilidad(l1)

print("[Operaciones invalidas]")
l2=Libro("Titulo","Autor",2)
realizarDevolucion(l2)
realizarPrestamo(l2)
realizarPrestamo(l2)
consultarDisponibilidad(l2)
x=input()