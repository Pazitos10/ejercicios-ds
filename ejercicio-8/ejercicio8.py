def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
    if precio_base <= 0:
        raise ValueError("el precio base debe ser positivo.")

    if porcentaje_descuento < 0:
        raise ValueError("el porcentaje de descuento debe ser positivo.")

    precio_rebajado = precio_base * (1 - porcentaje_descuento / 100)

    if es_vip:
        precio_rebajado = precio_rebajado * 0.95

    return precio_rebajado


def main():
    while True:
        try:
            precio_base = float(input("ingrese el precio base: "))

            if precio_base <= 0:
                raise ValueError("el precio debe ser positivo.")

            break
        except ValueError as error:
            print(f"valor invalido: {error}")

    while True:
        try:
            porcentaje = float(
                input("ingrese el porcentaje de descuento (enter para usar 10%): ") or 10
            )

            if porcentaje < 0:
                raise ValueError("el descuento no puede ser negativo.")

            break
        except ValueError as error:
            print(f"valor invalido: {error}")

    while True:
        vip = input("el cliente es vip? (s/n): ").lower()

        if vip == "s":
            es_vip = True
            break
        elif vip == "n":
            es_vip = False
            break
        else:
            print("ingrese s o n.")

    try:
        precio_final = calcular_precio_final(
            precio_base,
            porcentaje,
            es_vip
        )

        print(f"precio final: ${precio_final:.2f}")

    except ValueError as error:
        print(f"error: {error}")


if __name__ == "__main__":
    main()