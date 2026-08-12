def analizar_temperaturas(temperaturas):
    if len(temperaturas) == 0:
        return 0, 0, 0.0
    
    maxima = max(temperaturas)
    minima = min(temperaturas)
    prom = sum(temperaturas) / len(temperaturas)
    
    return maxima, minima, prom


if __name__ == "__main__":
    temp = [10.0, 1.2, 3.4, 5.5, 9.9]
    tempMax, tempMin, tempProm = analizar_temperaturas(temp)
    print(f"Temperatura mínima: {tempMin}")
    print(f"Temperatura máxima: {tempMax}")
    print(f"Temperatura promedio: {tempProm}")