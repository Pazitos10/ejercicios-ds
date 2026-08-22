class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = float(saldo)
        
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"El deposito tuvo exito. Se depositó: {monto:.2f}")
        else:
            print("El monto debe ser mayor a 0 para depositar")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a 0")
        elif self.saldo >= monto:
            self.saldo -= monto
            print(f"El retiro tuvo exito. Se retiró: {monto:.2f}")
        else:
            print("El monto supera el saldo actual")
    
    def mostrar_info(self):
        print(f"El titular de la cuenta es: {self.titular}")
        print(f"El saldo de la cuenta es: {self.saldo}")
       

if __name__ == "__main__":
    c1 = CuentaBancaria("pepe")
    c2 = CuentaBancaria("juancito", 100.0)
    c3 = CuentaBancaria("pepito", 200.0)
    
    c1.mostrar_info()
    c1.depositar(50.0)
    c1.mostrar_info()
    print()
    c2.mostrar_info()
    c2.retirar(10.0)
    c2.mostrar_info()
    print()
    c3.mostrar_info()
    c3.retirar(250.0)
    c3.mostrar_info()
    c3.depositar(-10)
    c3.mostrar_info()