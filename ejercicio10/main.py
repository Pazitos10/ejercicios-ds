from biblioteca.modelos.libro import libro
from biblioteca.servicios.prestamo import realizarPrestamo,realizarDevolucion,consultaDisponible


if __name__ == "__main__":
    l1 = libro("Maria","Autor1",1254)
    l2 = libro("Pedro","Autor2",1254,False)
    l3 = libro("Jose","Autor3",1254)
    l4 = libro("Laura","Autor4",1254,False)

    realizarPrestamo(l1)
    realizarDevolucion(l2)
    consultaDisponible(l4)