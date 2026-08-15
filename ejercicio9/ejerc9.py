class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
        else:
            raise ValueError("El monto a depositar debe ser mayor a 0.")

    def retirar(self, monto):
        if self.saldo >= monto:
            if monto > 0:
                self.saldo -= monto
            else:
                raise ValueError("El monto a retirar debe ser mayor a 0.")
        else:
            raise ValueError("No tiene saldo disponible.")

    def mostrar_info(self):
        print(f"Titular: {self.titular}")
        print(f"Saldo: {self.saldo}")


if __name__ == "__main__":
    cuenta = CuentaBancaria("Juan Perez", 1000)
    cuenta.depositar(500.50)
    cuenta.retirar(200.10)
    cuenta.mostrar_info()

    cuenta2 = CuentaBancaria("Marcelo Gallardo")
    cuenta2.depositar(5000)
    cuenta2.retirar(20)
    cuenta2.mostrar_info()

    cuenta3 = CuentaBancaria("Lionel Messi", 1000000)
    cuenta3.depositar(500000)
    cuenta3.retirar(200000)
    cuenta3.mostrar_info()



