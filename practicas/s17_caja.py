# Cajero automático (sesión 17). Faltan dos métodos: deposit y withdraw.
class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        return self.balance

    def deposit(self, amount):
        # Suma amount al saldo
        pass

    def withdraw(self, amount):
        # Si el saldo alcanza, resta amount. Si no, muestra "Fondos insuficientes"
        pass

cajero = ATM(500)
cajero.deposit(200)
cajero.withdraw(1000)
cajero.withdraw(300)
print("Saldo final:", cajero.check_balance())
