class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"Se depositaron ${monto:.2f} en la cuenta de {self.titular}.")
        else:
            print(f"El monto a depositar debe ser mayor a 0.")

    def retirar(self, monto):
        if monto > 0:
            if self.saldo >= monto:
                self.saldo -= monto
                print(f"Se retiraron ${monto:.2f} de la cuenta de {self.titular}.")
            else:
                print(f"Fondos insuficientes. Intenta retirar ${monto:.2f} pero el saldo es ${self.saldo:.2f}.")
        else:
            print(f"El monto a retirar debe ser mayor a 0.")

    def mostrar_info(self):
        print(f"Titular: {self.titular} Saldo actual: ${self.saldo:.2f}")


if __name__ == "__main__":
    
    print("Creando las cuentas")
    cuenta_1 = CuentaBancaria("Ana Lopez")
    cuenta_2 = CuentaBancaria("Carlos Gomez", 5000.0)
    
    cuenta_1.mostrar_info()
    cuenta_2.mostrar_info()
    
    print("\nOperaciones en Cuenta Ana")
    cuenta_1.depositar(1500.50)
    cuenta_1.retirar(500.0)
    cuenta_1.retirar(2000.0) 
    cuenta_1.mostrar_info()
    
    print("\nOperaciones en Cuenta Carlos")
    cuenta_2.depositar(-200)   
    cuenta_2.retirar(4999.0)
    cuenta_2.mostrar_info()