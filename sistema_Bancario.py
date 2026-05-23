from abc import ABC, abstractmethod
from typing import final

lista = []
class CuentaBancaria(ABC):
    def __init__(self,titular, saldo):
        self.titular = titular
        self.saldo = saldo
        
    @abstractmethod
    def retirar(self,monto):
        pass

    def depositar(self,monto):
        self.saldo += monto
        print(f"Depósito de {monto} exitoso.")
        # esta onda aumenta el saldo

    @final
    def mostrar_saldo(self):
        print(f"Tu saldo mi dog {self.titular} actual es de {self.saldo}")


    

class CuentaAhorro(CuentaBancaria):
    def __init__(self, titular="", saldo=0):
        CuentaBancaria.__init__(self,titular,saldo)

    def crear_cuenta_ahorro(self):
        print("\n=== Creando cuenta ahorro===")
        self.titular = input("Ingresa tu nombre mi dog:")
        self.saldo = int(input("Ingresa con cuanto saldo queres crear la cuenta: "))
        nuevo_usuario = CuentaAhorro(self.titular,self.saldo)
        lista.append(nuevo_usuario)
        print("CUENTAahorro creada con exito, a gastar el billete")
        

    def retirar(self, monto):

        if self.saldo >= monto:
            self.saldo -= monto
            print(f"Acbas de retirar {monto} tu saldo es {self.saldo} bien ahi ")
        else:
            print(f"Lo siento dog no podes retirar esa cantidd en tu cuenta")
    
    def depositar(self, monto):
        self.saldo += monto
        print(f"acabas de depositar {monto } a {self.titular} saldo ahora es de {self.saldo}")



    
class  CuentaCorriente(CuentaBancaria):
    def __init__(self, titular="", saldo=0):
        CuentaBancaria.__init__(self,titular,saldo)

    def crear_cuenta_corriente(self):
        print("\n=== Creando cuenta corriente===")
        self.titular = input("Ingresa tu nombre mi dog:")
        self.saldo = int(input("Con cuanto queres abrir la cuenta mi dog :"))
        nuevo_usuario = CuentaCorriente(self.titular,self.saldo)
        lista.append(nuevo_usuario)
        print("Bien cuenta CUENTAcorriente crea con exito a vacanaliar")


    def retirar(self, monto):
        self.saldo -= monto
        print(f"Se ha retirado: {monto}")
        print(f"Tu saldo actual es: {self.saldo}")
    
    
    def depositar(self,monto):
        self.saldo += monto
        print(f"Se ha depositado {monto} bien ahi")
  
def buscar_cuenta(nombre):

    for cuenta in lista:

        if cuenta.titulagr == nombre:
            return cuenta

    return None


def menu():
    while True:
            print(f"\n=== Menu interactivo mi dog ===")
            print("1. Crear cuenta ahorro")
            print("2. Crear cuenta corriente")
            print("3. Depositar")
            print("4. Retirar")
            print("5. Mostrar saldo")
            print("6. Salir")

            opcion = input("Seleccione una opcion: ")
            if opcion == "1":
                cuenta = CuentaAhorro()
                cuenta.crear_cuenta_ahorro()

            elif  opcion == "2":
                cuenta = CuentaCorriente()
                cuenta.crear_cuenta_corriente()

            elif opcion == "3":
                if not lista:
                     print("No hay cuentas creadas como pensas depositar caballo")
                else:
                     nombre = input("Ingrese el nombre del titular: ")
                     cuenta = buscar_cuenta(nombre)
                     if cuenta:
                        monto = int(input("Ingrese el monto a depositar: "))
                        cuenta.depositar(monto)
                     else:
                        print("Cuenta no encontrada")

            elif opcion == "4":
                if not lista:
                    print("no hay cuentas creadas caballo como pensas  retirar si no hay cuentas ")
                else:
                    nombre = input("ingresa el nombre del titular bro:")
                    cuenta = buscar_cuenta(nombre)
                    if cuenta:
                        monto = int(input("Ingrese el monto a retirar bro: "))
                        cuenta.retirar(monto)
                    else:
                        print("lo siento mi dog cuenta no encontrada salado")

            elif opcion == "5":
                if not lista:
                    print("No hay cuentas creadas caballo como pensas ver saldo")
                else:
                    nombre = input("Ingrese el nombre del titular: ")
                    cuenta = buscar_cuenta(nombre)
                    if cuenta:
                        cuenta.mostrar_saldo()

                    else:
                        print("Cuenta no encontrada")

            elif opcion == "6":
                print("Saliendo...")
                break
            else:
                print("Opcion invalida caballo no ves que son ddel 1-6")

menu()
