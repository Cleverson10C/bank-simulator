# 🏦 Simulador Bancário

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-527866?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## 📋 Sobre o projeto

O **Simulador Bancário** é uma aplicação desktop educacional para praticar cadastro de clientes, gerenciamento de contas e movimentação de saldos.

### Como funciona na prática

1. Cadastre um cliente e uma conta inicial. Após o login, o painel permite consultar o saldo e criar contas adicionais para o mesmo cliente.
2. As operações simuladas incluem depósito, saque com verificação de saldo e transferência entre contas do próprio cliente.

### Como o projeto é construído

A interface usa CustomTkinter e os dados ficam em um banco SQLite local. Os valores movimentados pertencem à simulação.

## ✨ Funcionalidades

- **Gestão de Clientes**: Criar clientes com nome, CPF e senha
- **Múltiplas Contas**: Cada cliente pode ter várias contas bancárias
- **Consultar Saldo**: Verificar o saldo disponível de cada conta
- **Sacar**: Realizar saques com validação de saldo suficiente
- **Depositar**: Realizar depósitos em contas
- **Transferir Saldo**: Transferir valores entre contas
- **Interface Gráfica**: Com `customtkinter`
- **Persistência de Dados**: Com SQLite
- **CPF e senha guardados com hash**: proteção adicional dos dados

## 📦 Pré-requisitos

- Python 3.10 ou superior
- `tkinter` instalado (normalmente já vem com o Python)
- `customtkinter`

## ⚙️ Instalação

No terminal do projeto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Se usar `cmd`:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 🚀 Como executar

```powershell
python app.py
```

## 🗂️ Estrutura do projeto

```text
bank-simulator/
├── app.py            # Ponto de entrada do simulador
├── ui.py             # Telas de cadastro, login, contas e movimentações simuladas
├── database.py       # Persistência de clientes e contas e operações de saldo
├── database.db       # Banco SQLite gerado localmente
├── requirements.txt  # Dependências do aplicativo desktop
└── README.md         # Documentação do projeto
```

## 📌 Observações

- O cadastro abre em janela própria e, após criar o cliente, essa janela é fechada
- O login também é feito em janela separada do painel do cliente
- Você pode criar contas adicionais pelo painel do cliente
- A transferência é realizada entre contas do mesmo cliente
- CPF e senha são armazenados de forma segura usando hash

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)

Desenvolvido como simulador educacional de operações bancárias.
