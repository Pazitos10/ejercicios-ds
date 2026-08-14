def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
	if precio_base <= 0 or porcentaje_descuento <= 0:
		raise ValueError("precio base y porcentaje descuento deben ser positivos")

	precio_rebajado = precio_base * (1 - porcentaje_descuento / 100)

	if es_vip:
		precio_rebajado *= 0.95

	return precio_rebajado


def main():
	print(calcular_precio_final(1000))
	print(calcular_precio_final(1000, 20, True))


if __name__ == "__main__":
	main()
