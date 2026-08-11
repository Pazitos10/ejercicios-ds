class CuentaBancaria:
    def __init__(self, titular, saldo = 0.0):
       self.titular = titular
       self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
        else:
            print("valor invalido")

    def retirar(self, monto):
        if monto > self.saldo:
            print("valor invalido")
        else:
            self.saldo -= monto

    def mostrar_info(self):
        print(f"titular: {self.titular}")     
        print(f"saldo: {self.saldo}")           
      
  




p1 = CuentaBancaria("pedro")

print(p1.titular)
print(p1.saldo)
p1.depositar(20000)
p1.retirar(15000)

p1.mostrar_info()

