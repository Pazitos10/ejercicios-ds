def main():
    while True:
        try:
            pasaje = float(input("ingrese el costo estimado del pasaje: "))
            break
        except ValueError:
            print("valor invalido, ingrese un número")


    while True:
        try:
            alojamiento = float(input("ingrese el costo del alojamiento por noche: "))
            break
        except ValueError:
            print("valor invalido, ingrese un numero.")


    while True:
        try:
            noches = int(input("ingrese la cantidad de noches del viaje: "))
            break
        except ValueError:
            print("valor invalido. ingrese un numero entero.")


    while True:
        try:
            dinero = float(input("ingrese el dinero disponible: "))
            break
        except ValueError:
            print("valor invalido. ingrese un numero.")



    costo_alojamiento = alojamiento * noches
    costo_total = pasaje + costo_alojamiento
    dinero_suficiente = dinero >= costo_total

    print("\n--- RESUMEN DEL VIAJE ---")
    print(f"Costo del alojamiento:  ${costo_alojamiento:.2f}")
    print(f"Costo total del viaje:  ${costo_total:.2f}")
    print(f"el dinero es suficiente?:    {dinero_suficiente}")

if __name__ == "__main__":
    main()