def main():

    precio = calcular_precio_final(1000)
    print(f"precio base de 1000 y sin ser vip da: {precio}")

    precio = calcular_precio_final(1000, es_vip=True)
    print(f"precio base de 1000 y ser vip da: {precio}")

    precio = calcular_precio_final(100,20)
    print(f"precio base de 100 y descuento del 20% da: {precio}")

    try:
        calcular_precio_final(-500)
    except ValueError as error:
        print(f"{error}")

def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):

    if precio_base < 0 or porcentaje_descuento < 0:
        raise ValueError("Error, el precio base y el porcentaje de descuento deben ser valores positivos.")
    
    descuento_inicial = precio_base * (porcentaje_descuento / 100)
    precio_rebajado = precio_base - descuento_inicial
    
    if es_vip:
        descuento_vip = precio_rebajado * 0.05
        precio_rebajado = precio_rebajado - descuento_vip
        
    return precio_rebajado

if __name__ == "__main__":
    main()
