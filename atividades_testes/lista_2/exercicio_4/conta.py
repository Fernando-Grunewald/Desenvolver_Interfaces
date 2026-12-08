class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, deposito):
        self.saldo += deposito

    def sacar(self, saque):
        if saque > self.saldo:
            raise ValueError("Saldo insuficienti.")

        self.saldo -= saque

         

        