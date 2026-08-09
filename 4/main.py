def convert_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def convert_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def main():
    valor = float(input("Ingrese un valor numerico de temperatura: "))
    escala_original = input("Ingrese la escala original (Celsius o Fahrenheit): ").strip().lower()

    if escala_original in ("celsius", "c", "celcius"):
        convertido = convert_fahrenheit(valor)
        escala_final = "Fahrenheit"
    elif escala_original in ("fahrenheit", "f"):
        convertido = convert_celsius(valor)
        escala_final = "Celsius"
    else:
        print("Escala original no valida. Use Celsius o Fahrenheit.")
        return

    print(f"Valor original: {valor:.2f} {escala_original.title()}")
    print(f"Valor convertido: {convertido:.2f} {escala_final}")


if __name__ == "__main__":
    main()