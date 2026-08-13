def analizar_temperaturas(registros):
    maximo = max(registros)
    minimo = min(registros)
    promedio = sum(registros) / len(registros)

    return maximo, minimo, promedio


def main():
    temperaturas = [25, 30, 18, 22, 27, 31]

    maximo, minimo, promedio = analizar_temperaturas(temperaturas)

    print(f"temperatura maxima: {maximo}")
    print(f"temperatura minima: {minimo}")
    print(f"temperatura promedio: {promedio:.2f}")


if __name__ == "__main__":
    main()