#%%
class ContaBancaria:
    def __init__(self, titular, numero_conta, saldo_inicial=0.0):
        # Atributos "privados"
        self.__titular = titular
        self.__numero_conta = numero_conta
        self.__saldo = saldo_inicial

    # Método para consultar o saldo
    def get_saldo(self):
        return self.__saldo

    # Método para depositar
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito realizado: R$ {valor}")
        else:
            print("Valor de depósito inválido!")

    # Método para sacar
    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido!")
        elif valor > self.__saldo:
            print("Saldo insuficiente!")
        else:
            self.__saldo -= valor
            print(f"Saque realizado: R$ {valor}")

# Testando
if __name__ == "__main__":
    conta = ContaBancaria("Gabriel", 1234, 500)

    conta.depositar(200)
    conta.sacar(100)

    print("Saldo final:", conta.get_saldo())

# %%
