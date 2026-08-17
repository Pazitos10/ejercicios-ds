"""Escribir un programa que contenga una función 
calcular_precio_final(precio_base, porcentaje_descuento=10, es_vip=False).
    a. Si el cliente es VIP (es_vip=True), se le descuenta un 5% extra sobre el precio ya rebajado.
    b. Validar que los valores ingresados sean positivos (lanzar una excepción ValueError si esto no es así).
Invocar a la función varias veces con diferentes parámetros para comprobar el funcionamiento correcto"""

PORCENTAJE_DESCUENTO_VIP=5

def calcular_precio_final(precio_base,porcentaje_descuento=10,es_vip=False):
    if precio_base <= 0 or porcentaje_descuento <= 0:
        raise ValueError
    if porcentaje_descuento>=100:
        print(f"El porcentaje de descuento ({porcentaje_descuento}%) no es valido")

    precio_final=precio_base*((100-porcentaje_descuento) / 100)
    if es_vip==True:
        precio_final*=((100-PORCENTAJE_DESCUENTO_VIP)/100)
    return precio_final

p1=calcular_precio_final(100,5,False)
p2=calcular_precio_final(200,50,False)
p3=calcular_precio_final(200,50,True)
print(f"Precios finales (Invocaciones sin excepcion): ${p1}, ${p2}, ${p3}")
try:
    p4=calcular_precio_final(100,0,False)
except:
    if ValueError:
        print("Error: Valor de precio o descuento invalidos")
try:
    p5=calcular_precio_final(0,100,False)
except:
    if ValueError:
        print("Error: Valor de precio o descuento invalidos")
x=input()