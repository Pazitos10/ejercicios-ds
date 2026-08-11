class CuentaBancaria :
    def __init__(self, titular, saldo = 0.0):
        self.titular = titular
        self.saldo = saldo 

    def depositar(self,monto):
        if  monto <= 0: 
           print("El monto debe ser mayor a 0")
        else:
            self.saldo += monto

    def retirar(self,monto):
        if  monto <= 0: 
            print("El monto debe ser mayor a 0")
        elif  monto > self.saldo:
            print("El monto supera el saldo")
        else:
            self.saldo -= monto

    def mostrar_info(self):
        print(f"El titular de la cuenta es: {self.titular} y el saldo actual es de {self.saldo}")

if __name__ == "__main__":
    c1 = CuentaBancaria("Pepito", 485.36)
    c2 = CuentaBancaria("Octavio", 12000.00)
    c3 = CuentaBancaria("Hernesto", 15400.50)
    c4 = CuentaBancaria("Victoriano", 45200.50)

    c1.depositar(500)
    c1.mostrar_info()
    c2.retirar(10000)
    c2.mostrar_info()
    c3.depositar(-5)
    c3.mostrar_info()
    c4.retirar(46000)
    c4.mostrar_info()
    c1.retirar(0)
