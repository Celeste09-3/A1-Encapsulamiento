#Definicion de la clase
class CuentaBancaria:
    #Constructor
    def __init__(self, titular, saldo_inicial=0):
        self.__titular = titular  #Atributo privado   
        self.__saldo = saldo_inicial #Atributo privado

    #Metodo para depositar en la cuenta
    def depositar(self, cantidad):
        #Comprobar que la cantidad ingresada es positiva
        if cantidad <= 0:
            print("Hay un error, no se pueden hacer depositos de cero o negativos.")
        else:
            #Si la cantidad es valida se añade al saldo
            self.__saldo += cantidad
            print(f"Depósito realizado, tu nuevo saldo es: {self.__saldo}")
    
    #Metodo para retirar 
    def retirar(self, cantidad):
        #Comprobar que la cantidad sea positiva
        if cantidad <= 0:
            print("Hay un error, no se pueden hacer retiros de cero o negativos.")
        #Comprobar que el saldo sea suficiente para realiza el retiro
        elif cantidad > self.__saldo:
            print("No hay saldo suficiente para realizar el retiro.")
        #Si cumple lo anterior se realiza el retiro
        else:
            self.__saldo -= cantidad
            print(f"Retiro exitoso, tu nuevo saldo es: {self.__saldo}")

    #Metodo para consultar el saldo
    def consultar_saldo(self):
        return self.__saldo

    #Metodo para consultar el titular 
    def consultar_titular(self):
        return self.__titular
