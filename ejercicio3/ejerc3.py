import sys #paquete que permite acceder a argumentos de la línea de comandos

if __name__ == "__main__":
    costo_pasaje = float(input("Ingrese el costo del pasaje: $ \n"))
    costo_alojamiento = float(input("Ingrese el costo del alojamiento por dia: $ \n"))
    cant_noches = int(input("Ingrese la cantidad de dias: \n"))
    dinero_disp = float(input("Ingrese la cantidad de dinero que dispone: $ \n"))

    costo_total = costo_pasaje + (costo_alojamiento * cant_noches)

    print("\n--- RESUMEN DEL VIAJE ---")
    print(f"Costo del pasaje:          ${costo_pasaje:.2f}")
    print(f"Costo total alojamiento:   ${costo_alojamiento * cant_noches:.2f} ({cant_noches} noches)")
    print(f"Costo total del viaje:     ${costo_total:.2f}")
    print(f"Dinero disponible:         ${dinero_disp:.2f}")
    print("-------------------------")

    suficiente = dinero_disp >= costo_total 
    if suficiente:
        diferencia = dinero_disp - costo_total
        print(f"El dinero es suficiente. Te quedan ${diferencia:.2f} a favor.")
    else:
        faltante = costo_total - dinero_disp
        print(f"El dinero NO es suficiente. Te faltan ${faltante:.2f}.")


    #El programa debe calcular el costo total del viaje y determinar
    #(con un booleano) si el dinero disponible es suficiente.
    #Muestra un resumen formateado con los resultados. Ver
    #input() y f-strings.
