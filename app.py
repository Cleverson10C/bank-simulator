# Simulação de um sistema bancário simples com classes Cliente e ContaBancaria
# Classe Cliente representa um cliente do banco.
class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.contas = []
        
    # Método para adicionar uma conta ao cliente
    def adicionar_conta(self, conta):
        self.contas.append(conta)
        
    # Método para buscar uma conta pelo número da conta
    def buscar_conta(self, numero_conta):
        numero_conta = numero_conta.strip()
        if numero_conta.isdigit() and len(numero_conta) < 4:
            numero_conta = numero_conta.zfill(4)
        for conta in self.contas:
            if conta.numero_conta == numero_conta:
                return conta
        return None

# Classe ContaBancaria representa uma conta bancária associada a um cliente.
class ContaBancaria:
    def __init__(self, numero_conta, nome_conta, agencia, saldo, titular):
        self.numero_conta = numero_conta
        self.nome_conta = nome_conta
        self.agencia = agencia
        self.saldo = saldo
        self.titular = titular
        
    # Método para consultar o saldo da conta
    def consultar_saldo(self):
        return self.saldo
    
    # Método para realizar um saque da conta
    def sacar(self, valor):
        if valor <= 0:
            return False, f"{self.nome_conta} ({self.numero_conta}): value of withdrawal must be positive."
        if self.saldo <= 0:
            return False, f"{self.nome_conta} ({self.numero_conta}): no available balance."
        if valor > self.saldo:
            return False, f"{self.nome_conta} ({self.numero_conta}): saldo insuficiente."
        self.saldo -= valor
        return True, f"{self.nome_conta} ({self.numero_conta}): saque de R$ {valor:.2f} realizado com sucesso."
    
    # Método para realizar um depósito na conta
    def depositar(self, valor):
        if valor <= 0:
            return False, f"{self.nome_conta} ({self.numero_conta}): value of deposit must be positive."
        self.saldo += valor
        return True, f"{self.nome_conta} ({self.numero_conta}): depósito de R$ {valor:.2f} realizado com sucesso."
        
# Simulação de uso do sistema bancário
if __name__ == "__main__":
    cliente = Cliente("Ana", "12345678900")

    conta1 = ContaBancaria("0001", "Conta Corrente", "1234", 1000.0, cliente)
    conta2 = ContaBancaria("0002", "Conta Poupança", "1234", 200.0, cliente)

    cliente.adicionar_conta(conta1)
    cliente.adicionar_conta(conta2)

    print(f"Bem-vindo(a), {cliente.nome}!")

    while True:
        print("-" * 50)
        print("Escolha uma opção:")
        print("1 - Ver saldo")
        print("2 - Sacar")
        print("3 - Depositar")
        print("4 - Sair")

        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "4":
            print(f"Até logo, {cliente.nome}!")
            break

        elif opcao not in ("1", "2", "3"):
            print("Opção inválida. Tente novamente.")
            continue

        print("Contas disponíveis:")
        for conta in cliente.contas:
            print(f"- {conta.nome_conta} ({conta.numero_conta})")

        numero_conta = input("Digite o número da conta: ").strip()
        conta_escolhida = cliente.buscar_conta(numero_conta)

        if conta_escolhida is None:
            print("Conta não encontrada para este cliente.")
            continue

        if opcao == "1":
            print(
                f"Saldo atual da {conta_escolhida.nome_conta} "
                f"({conta_escolhida.numero_conta}): "
                f"R$ {conta_escolhida.consultar_saldo():.2f}"
            )
        elif opcao == "2":
            valor = float(
                input(
                    f"Digite o valor de saque da {conta_escolhida.nome_conta} "
                    f"({conta_escolhida.numero_conta}): R$ "
                )
            )
            sucesso, mensagem = conta_escolhida.sacar(valor)
            print(mensagem)
        elif opcao == "3":
            valor = float(
                input(
                    f"Digite o valor de depósito da {conta_escolhida.nome_conta} "
                    f"({conta_escolhida.numero_conta}): R$ "
                )
            )
            sucesso, mensagem = conta_escolhida.depositar(valor)
            print(mensagem)
