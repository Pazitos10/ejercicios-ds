"""
Escribe un programa con una función llamada analizar_temperaturas(registros) que reciba 
una lista de números (temperaturas).
    a. La función debe retornar en una sola tupla: el valor máximo, el valor mínimo y el promedio de las
temperaturas. (ver operaciones con listas)
    b. Invocar a la función con datos de prueba e imprimir los resultados desmpaquetándolos.
"""

def analizar_temperaturas(temperaturas):
    cantTemperaturas=len(temperaturas)
    if cantTemperaturas==0:
        print("Error: No se han ingresado temperaturas")
        return (0,0,0)
    maxTemp = temperaturas[0]
    minTemp = temperaturas[0]
    sumaTemperaturas=0
    
    for t in temperaturas:
        sumaTemperaturas+=t
        if t > maxTemp:
            maxTemp=t
        elif t < minTemp:
            minTemp=t

    promTemp = sumaTemperaturas/cantTemperaturas
    return (maxTemp,minTemp,promTemp)

lista=[20,21,24,26,25]
resultado=analizar_temperaturas(lista)
maximo,minimo,promedio=resultado
print(f"""[RESULTADOS]
El valor maximo obtenido fue: {maximo}°C
El valor minimo fue: {minimo}°C
Y el promedio calculado es de: {promedio}°C
""")
x=input()