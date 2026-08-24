import sys

def main():
    if len(sys.argv) > 1:
        arg1 = sys.argv[1].capitalize()
        print(f"Hola {arg1}")
    else:
        print("Hola Mundo")

if __name__ == "__main__":
    main()