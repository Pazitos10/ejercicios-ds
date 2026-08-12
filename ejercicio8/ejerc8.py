#Escribir un programa que contenga una función
#calcular_precio_final(precio_base,
#porcentaje_descuento=10, es_vip=False).
#a. Si el cliente es VIP (es_vip=True), se le descuenta un
#5% extra sobre el precio ya rebajado.
#b. Validar que los valores ingresados sean positivos
#(lanzar una excepción ValueError si esto no es así).
#Invocar a la función varias veces con diferentes parámetros
#para comprobar el funcionamiento correcto.

def calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False):
    if precio_base <= 0:
        raise ValueError("El precio base debe ser un valor positivo mayor a 0")
    if es_vip:
        porcentaje_descuento += 5
        precio_final = precio_base - (precio_base * porcentaje_descuento / 100)
    else:
        precio_final = precio_base - (precio_base * porcentaje_descuento / 100)
    return precio_final

if __name__ == "__main__":
    try:
        precio_base = float(input("Ingrese el precio base:"))
        precio_final = calcular_precio_final(precio_base)
        print(f"El precio final es: {precio_final}")
    except ValueError as e:
        print(f"Error: {e}")

