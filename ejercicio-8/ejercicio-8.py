def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
    if precio_base < 0 or porcentaje_descuento < 0:
        raise ValueError("Solo se permiten valores positivos")

    precio_final = precio_base * (1 - (porcentaje_descuento / 100))

    if(es_vip):
        precio_final *= (1 - 0.05)

    return precio_final

print(calcular_precio_final(10))
print(calcular_precio_final(10,20))
print(calcular_precio_final(10,20,True))
