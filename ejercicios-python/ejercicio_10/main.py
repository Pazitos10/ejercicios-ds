from biblioteca.modelos.libro import Libro

from biblioteca.servicios import prestamo

def main():

    libro1 = Libro("El Principito", "Antoine de Saint-Exupéry", "978-3-16-148410-0")
    
    print(f"¿El libro está disponible?: {prestamo.consultar_disponibilidad(libro1)}\n")
    
    prestamo.realizar_prestamo(libro1)
    
    print(f"¿El libro está disponible?: {prestamo.consultar_disponibilidad(libro1)}\n")
    
    prestamo.realizar_prestamo(libro1)
    
    prestamo.realizar_devolucion(libro1)
    print(f"¿El libro está disponible?: {prestamo.consultar_disponibilidad(libro1)}")

if __name__ == "__main__":
    main()