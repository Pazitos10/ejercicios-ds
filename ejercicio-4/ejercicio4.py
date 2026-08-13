def a_celsius(temperatura):
    return (temperatura - 32) * 5 / 9

def a_fahrenheit(temperatura):
    return (temperatura * 9 / 5) + 32

def main():
    while True:
        try:
            temperatura = float(input("ingrese el valor de temperatura: "))
            break
        except ValueError:
            print("valor invalido, ingrese un numero.")

    while True:
        escala = input("ingrese la escala original (C/F): ").upper()

        if escala == "C" or escala == "F":
            break

        print("escala invalida, ingrese C o F.")

    if escala == "C":
        convertido = a_fahrenheit(temperatura)
        print(f"{temperatura:.2f} C = {convertido:.2f} F")

    else:
        convertido = a_celsius(temperatura)
        print(f"{temperatura:.2f} F = {convertido:.2f} C")


if __name__ == "__main__":
    main()