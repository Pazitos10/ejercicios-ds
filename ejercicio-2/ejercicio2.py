import sys

def main():
    if(len(sys.argv) < 2):
        print("Error: Debes proporcionar un nombre como argumento.")
    else:
        nombre = sys.argv[1]
        print(f"¡Hola {nombre.capitalize()}!")


if __name__ == "__main__":
    main()