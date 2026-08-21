def analizar_temperaturas(registros):
    temp_max = max(registros)
    temp_min = min(registros)
    
    promedio = sum(registros) / len(registros)
    
    return temp_max, temp_min, promedio


if __name__ == "__main__":
    temperaturas_semana = [22.5, 25.0, 19.8, 30.1, 15.5, 24.2, 21.0]
    
    print(f"Registros: {temperaturas_semana}\n")

    maxima, minima, prom = analizar_temperaturas(temperaturas_semana)

    print("Resumen del Análisis")
    print(f"Temperatura Maxima:  {maxima}°C")
    print(f"Temperatura Minima:  {minima}°C")
    print(f"Temperatura Promedio: {prom:.2f}°C")