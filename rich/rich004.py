from rich import print
from rich import inspect

class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos.
    """

    def __init__(self, id, nome, saldo=0):
        self.id = id
        self.nome = nome
        self.saldo = saldo
        print(f"Conta {self.id} criada com sucesso. Saldo R${self.saldo:,.2f}")


    def __str__(self) -> str:
        return f"A conta {self.id} de {self.nome} tem R${self.saldo:,.2f} de saldo."

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor:,.2f} da conta {self.id} autorizado.")

    def sacas(self, valor):
        if valor > self.saldo:
            print(f"Saque negado de R${valor:,.2f} na conta {self.id}: SALDO INSUFICIENTE")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor:,.2f} da conta {self.id} autorizado.")



c1 = ContaBancaria(112, "Gustavo", 3000)
c1.depositar(500)
c1.sacas(20000)
inspect(c1)
