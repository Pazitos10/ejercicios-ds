def calcular_precio_final(precio_base,porcentaje_decuento=10,es_vip=False):

    if precio_base < 0:
        raise ValueError("El precio base no puede ser negativo.")
    else:
        valor_descuento = precio_base * (porcentaje_decuento / 100)
        if es_vip:
            precio = precio_base - valor_descuento 
            valor_descuento_vip = precio * 0.05
            return precio - valor_descuento_vip
        else:
            return precio_base - valor_descuento


if __name__ == "__main__":

    try:
        precio_final = calcular_precio_final(10,True)
        print(f"El precio final del producto es: {precio_final:.2f}")

        precio_final = calcular_precio_final(10,False)
        print(f"El precio final del producto es: {precio_final:.2f}")
    except ValueError as e:
        print(e)