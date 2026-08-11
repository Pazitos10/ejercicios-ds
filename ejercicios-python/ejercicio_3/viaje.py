def main():
    print("Hola, ingrese el costo estimado de un pasaje")
    costo = float

    print("ahora ingrese el costo de alojamiento por noche")
    alojamiento = float

    print("ahora ingrese el número de días de alojamiento")
    Dias_alojamiento = int

    print("ahora ingrese el dinero que posee")
    saldo = float

    total = costo + (alojamiento * Dias_alojamiento)

    if total > saldo:
        print(f"no podra viajar, su saldo es de: \n{saldo} y el costo es de:\n{total}")
    else:
        print(f"si podra viajar, su saldo es de: \n{saldo}\ny el costo es de:\n{total}")
    

if __name__ == "__main__":
    main()