# Sistema Bancário Simples

Um simulador de sistema bancário desenvolvido em Python que permite gerenciar clientes, contas bancárias e realizar operações básicas como saques, depósitos e consultas de saldo.

## 🎯 Funcionalidades

- **Gestão de Clientes**: Criar e gerenciar informações de clientes (nome e CPF)
- **Múltiplas Contas**: Cada cliente pode ter várias contas bancárias
- **Consultar Saldo**: Verificar o saldo disponível em uma conta
- **Sacar**: Realizar saques com validações de saldo suficiente
- **Depositar**: Realizar depósitos em contas
- **Menu Interativo**: Interface simples e intuitiva via linha de comando

## 📋 Pré-requisitos

- Python 3.6 ou superior

## 🚀 Como Usar

1. **Executar a aplicação:**

```bash
python app.py
```

2. **Primeira execução:**
   - A aplicação carrega um cliente padrão (Ana) com duas contas:
     - Conta Corrente (0001) - Saldo inicial: R$ 1.000,00
     - Conta Poupança (0002) - Saldo inicial: R$ 200,00

3. **Operações disponíveis:**

| Opção | Descrição |
|-------|-----------|
| 1 | Ver saldo da conta selecionada |
| 2 | Realizar um saque |
| 3 | Realizar um depósito |
| 4 | Sair da aplicação |

## 📝 Exemplo de Uso

```
Bem-vindo(a), Ana!
--------------------------------------------------
Escolha uma opção:
1 - Ver saldo
2 - Sacar
3 - Depositar
4 - Sair

Digite a opção desejada: 1

Contas disponíveis:
- Conta Corrente (0001)
- Conta Poupança (0002)

Digite o número da conta: 1
Saldo atual da Conta Corrente (0001): R$ 1000.00
```

## 🏗️ Estrutura do Código

### Classe `Cliente`
Gerencia as informações do cliente e suas contas bancárias.

**Atributos:**
- `nome`: Nome do cliente
- `cpf`: CPF do cliente
- `contas`: Lista de contas associadas ao cliente

**Métodos:**
- `adicionar_conta(conta)`: Adiciona uma conta à lista do cliente
- `buscar_conta(numero_conta)`: Busca uma conta pelo número

### Classe `ContaBancaria`
Gerencia as operações de uma conta bancária.

**Atributos:**
- `numero_conta`: Identificador único da conta
- `nome_conta`: Nome descritivo da conta
- `agencia`: Número da agência
- `saldo`: Saldo disponível
- `titular`: Referência ao cliente titular

**Métodos:**
- `consultar_saldo()`: Retorna o saldo atual
- `sacar(valor)`: Realiza um saque com validações
- `depositar(valor)`: Realiza um depósito com validações

## ⚠️ Validações Implementadas

- ✅ Valores de saque e depósito devem ser positivos
- ✅ Saque só é permitido com saldo disponível
- ✅ Saldo insuficiente bloqueia o saque
- ✅ Números de conta com menos de 4 dígitos são preenchidos com zeros

## 💡 Possíveis Melhorias

- Adicionar persistência de dados (salvar em arquivo ou banco de dados)
- Implementar histórico de transações
- Adicionar sistema de autenticação/senha
- Criar interface gráfica (GUI)
- Adicionar testes unitários
- Suportar transferências entre contas

## 📄 Licença

Este projeto é de código aberto e pode ser utilizado livremente.

## 👤 Autor

Cleverson 
Desenvolvido como simulador educacional de operações bancárias.
