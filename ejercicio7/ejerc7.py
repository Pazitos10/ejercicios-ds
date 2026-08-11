#Escribe un programa con una función llamada
#analizar_temperaturas(registros) que reciba una
#lista de números (temperaturas).
#a. La función debe retornar en una sola tupla: el valor
#máximo, el valor mínimo y el promedio de las
#temperaturas. (ver operaciones con listas)
#b. Invocar a la función con datos de prueba e imprimir
#los resultados desmpaquetándolos.

if __name__ == "__main__":
    temperaturas = [23, 25, 19, 30, 10, 28]

    def analizar_temperaturas(temperaturas):
        temp_max = max(temperaturas)
        temp_min = min(temperaturas)
        temp_prom = sum(temperaturas) / len(temperaturas)

        respuesta = (temp_max, temp_min, temp_prom)
        return respuesta

    resultado = analizar_temperaturas(temperaturas)

    max_temp, min_temp, prom_temp = resultado
    print(f"Temperatura máxima: {max_temp}")
    print(f"Temperatura mínima: {min_temp}")
    print(f"Promedio de temperaturas: {prom_temp}")
