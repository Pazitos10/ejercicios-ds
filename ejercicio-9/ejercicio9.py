class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"se depositaron ${monto:.2f}.")
        else:
            print("el monto a depositar debe ser mayor a 0.")

    def retirar(self, monto):
        if monto <= 0:
            print("el monto a retirar debe ser mayor a 0.")
        elif monto <= self.saldo:
            self.saldo -= monto
            print(f"se retiraron ${monto:.2f}.")
        else:
            print("fondos insuficientes.")

    def mostrar_info(self):
        print(f"titular: {self.titular}")
        print(f"saldo actual: ${self.saldo:.2f}")


def main():
    cuenta1 = CuentaBancaria("juan", 1000.0)
    cuenta2 = CuentaBancaria("maria")

    print("--- cuenta 1 ---")
    cuenta1.mostrar_info()

    cuenta1.depositar(500)
    cuenta1.retirar(200)
    cuenta1.mostrar_info()

    print("\n--- cuenta 2 ---")
    cuenta2.mostrar_info()

    cuenta2.depositar(1500)
    cuenta2.retirar(300)
    cuenta2.mostrar_info()


if __name__ == "__main__":
    main()