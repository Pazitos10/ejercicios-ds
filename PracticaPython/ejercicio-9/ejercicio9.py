def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
    if precio_base <= 0 or porcentaje_descuento < 0:
        raise ValueError("El precio base debe ser mayor a 0 y el descuento no puede ser negativo.")
    
    descuento_normal = precio_base * (porcentaje_descuento / 100)
    precio_rebajado = precio_base - descuento_normal
    
    if es_vip:
        descuento_extra = precio_rebajado * 0.05
        precio_rebajado = precio_rebajado - descuento_extra
        
    return precio_rebajado


if __name__ == "__main__":
    print("Pruebas")

    resultado_1 = calcular_precio_final(1000)
    print(f"Prueba 1 (Solo precio): ${resultado_1}")
    
    resultado_2 = calcular_precio_final(1000, 20)
    print(f"Prueba 2 (Precio y 20% desc): ${resultado_2}")
    
    resultado_3 = calcular_precio_final(1000, 20, True)
    print(f"Prueba 3 (Precio, 20% desc y VIP): ${resultado_3}")
    
    resultado_4 = calcular_precio_final(1000, es_vip=True)
    print(f"Prueba 4 (Precio, descuento por defecto y VIP): ${resultado_4}")
    
    print("\nPrueba error")

    try:
        resultado_error = calcular_precio_final(-500)
    except ValueError :
        print(f"Excepcion capturada: {ValueError}")