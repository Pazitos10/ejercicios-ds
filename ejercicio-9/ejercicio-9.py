class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):     #por defecto en 0.0
        self.titular = titular
        self.saldo = saldo 

    def depositar(self, monto):
        if(monto > 0):
            self.saldo += monto
        else:
            print("Ingreso un valor negativo")

    def retirar(self, monto):
        if(monto <= self.saldo):
            self.saldo -= monto
        else:
            print("Fondos insuficientes")

    def mostrar_info(self):
        print(f"Titular: {self.titular} - Saldo: {self.saldo}")


c1 = CuentaBancaria("Juan", 1000)
c2 = CuentaBancaria("Pedro", 2000)

c1.depositar(100)
c1.mostrar_info()
c1.retirar(200)
c1.mostrar_info()

c2.depositar(1000)
c2.mostrar_info()
c2.retirar(500)
c2.mostrar_info()
