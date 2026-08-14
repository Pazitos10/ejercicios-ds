from biblioteca.modelos.libro import Libro
from biblioteca.servicios.prestamo import consultar_disponibilidad, devolver_libro, prestar_libro


def main():
	libro = Libro()
	libro.titulo = "Libro Test"
	libro.autor = "Robert"
	libro.isbn = "978-0132350884"
	libro.disponible = True

	print(consultar_disponibilidad(libro))
	prestar_libro(libro)
	print(consultar_disponibilidad(libro))
	devolver_libro(libro)
	print(consultar_disponibilidad(libro))


if __name__ == "__main__":
	main()


