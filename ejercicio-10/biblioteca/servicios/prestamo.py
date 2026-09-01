# Contiene funciones para gestionar el prestamo de libros
from biblioteca.modelos.libro import Libro 

def prestamo(libro):
    if(libro.disponible): 
        libro.disponible = False
        print("Libro prestado")
    else:
        print("Libro no disponible")

def devolucion(libro):
    if(libro.disponible == False): 
        libro.disponible = True
        print("Libro devuelto")
    else:
        print("Libro ya estaba disponible")

def consultar_disp(libro):
    print(f"Titulo: {libro.titulo}")
    print(f"Disponible: {libro.disponible}")


