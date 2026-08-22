def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
    if precio_base <= 0:
        raise ValueError("El precio debe ser un número positivo")
    if porcentaje_descuento < 0 or porcentaje_descuento > 100:
        raise ValueError("El porcentaje debe ser un número entre 0 y 100")
    
    precio_final = precio_base * (1 - porcentaje_descuento / 100)
    if es_vip:
        precio_final *= 0.95
    return precio_final

if __name__ == "__main__":
    try:
        resul = calcular_precio_final(100.0)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}")
    try:
        resul = calcular_precio_final(100.0, 20.0)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}")
    try:
        resul = calcular_precio_final(100.0, 25.0, True)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}")
    try:
        resul = calcular_precio_final(200.0)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}")    
    try:
        resul = calcular_precio_final(0.0)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}") 
    try:
        resul = calcular_precio_final(1.0, -2)
        print(f"El precio final es: {resul}")
    except ValueError as err:
        print(f"[Error] {err}")     
    