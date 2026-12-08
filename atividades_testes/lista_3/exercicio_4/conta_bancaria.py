class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def consultar_saldo(self):
        return self.saldo
    
    def depositar(self, deposito):
        self.saldo += deposito
