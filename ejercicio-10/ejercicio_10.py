"""
Crea una clase CuentaBancaria con los siguientes requisitos:
    a. Atributos de instancia: titular y saldo (por defecto en 0.0).
    b. Método depositar(monto): suma el monto al saldo si es mayor a 0.
    c. Método retirar(monto): resta el saldo si hay fondos suficientes, de lo contrario muestra un
       mensaje de error.
    d. Método mostrar_info(): imprime el titular y el saldo actual.
Crea un par de instancias y realizar operaciones para probarla.
"""

class CuentaBancaria:
    def __init__(self,nombre):
        self.titular = nombre
        self.saldo = 0

    def depositar(self,monto):
        if monto <= 0:
            print("Error: El monto a depositar debe ser positivo")
            return
        saldoPrevio=self.saldo
        self.saldo+=monto
        print(f"Deposito realizado con exito (${saldoPrevio} -> ${self.saldo})")

    def retirar(self,monto):
        if monto <= 0:
            print("Error: El monto a retirar debe ser positivo")
        elif monto > self.saldo:
            print (f"Error: El saldo (${self.saldo}) es insuficiente para el retiro solicitado (${monto})")
        else:
            saldoPrevio=self.saldo
            self.saldo-=monto
            print(f"Retiro realizado con exito (${saldoPrevio} -> ${self.saldo})")

    def mostrar_info(self):
        print(f"""[INFORMACION DE CUENTA]
Titular: {self.titular}.
Saldo actual: ${self.saldo}.
""")

c1=CuentaBancaria("Bodhi")
c1.mostrar_info()
c1.depositar(100)
c1.mostrar_info()

c2=CuentaBancaria("Hoxton")
c2.mostrar_info()
c2.depositar(100)
c2.retirar(50)
c2.mostrar_info()

c3=CuentaBancaria("Sydney")
c3.depositar(0)
c3.depositar(50)
c3.retirar(100)
c3.retirar(25)
c3.mostrar_info()

x=input()