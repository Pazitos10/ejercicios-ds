def analizar_temperaturas(registros):
    maximo = max(registros)
    minimo = min(registros)
    promedio = sum(registros) / len(registros)

    return (maximo, minimo, promedio)

temperaturas = [10, 21, 42, 35, 64]

maximo, minimo, promedio = analizar_temperaturas(temperaturas)

print(f"El valor máximo es: {maximo}")
print(f"El valor mínimo es: {minimo}")
print(f"El promedio es: {promedio}")

