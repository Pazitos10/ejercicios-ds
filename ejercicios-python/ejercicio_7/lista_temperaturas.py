

def main():
    temperaturas = [12, 4.0, 8.55, 9.223, 150.1, 10.05, 11.30004]
    
    maxima, minima, prom = analizar_temperaturas(temperaturas)
    
    print(f"lista de temperaturas: {temperaturas}")
    print(f"temperatura máxima: {maxima}°C")
    print(f"temperatura mínima: {minima}°C")
    
    print(f"temperatura promedio: {prom:.2f}°C") 

def analizar_temperaturas(registros):
    temp_max = max(registros)
    temp_min = min(registros)
    
    promedio = sum(registros) / len(registros)
    
    return (temp_max, temp_min, promedio)

if __name__ == "__main__":
    main()