def convGradosCaF(grados):
    res = (grados * 9/5) + 32
    print(f"El resultado de la conversion fue: {res:.2f}°F")
    
def convGradosFaC(grados):
    res = (grados - 32) * 5/9
    print(f"El resultado de la conversion fue: {res:.2f}°C")

if __name__ == "__main__":
    grados = float(input("Ingrese los grados: "))
    escala = int(input("Ingrese la escala: \n1- Celsius \n2- Fahrenheit \n"))
    if escala == 1:
        convGradosCaF(grados)
    else:
        convGradosFaC(grados)