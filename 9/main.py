class CuentaBancaria:
    titular = "Juan"
    saldo = 0.0

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a depositar debe ser positivo")
        self.saldo += monto

    def retirar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser positivo")
        if monto > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= monto

    def mostrar_saldo(self):
        return self.saldo

def main():
    cuenta = CuentaBancaria()
    print(f"Saldo inicial: {cuenta.mostrar_saldo()}")

    cuenta.depositar(1000)
    print(f"Saldo después del depósito: {cuenta.mostrar_saldo()}")

    cuenta.retirar(500)
    print(f"Saldo después del retiro: {cuenta.mostrar_saldo()}")

if __name__ == "__main__":
    main()