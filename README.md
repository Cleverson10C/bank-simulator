# Sistema Bancário Simples

Um simulador de sistema bancário desenvolvido em Python que permite gerenciar clientes, contas bancárias e realizar operações básicas com interface gráfica.

## 🎯 Funcionalidades

- **Gestão de Clientes**: Criar clientes com nome, CPF e senha
- **Múltiplas Contas**: Cada cliente pode ter várias contas bancárias
- **Consultar Saldo**: Verificar o saldo disponível de cada conta
- **Sacar**: Realizar saques com validação de saldo suficiente
- **Depositar**: Realizar depósitos em contas
- **Transferir Saldo**: Transferir valores entre contas
- **Interface Gráfica**: Com `customtkinter`
- **Persistência de Dados**: Com SQLite
- **CPF e senha guardados com hash**: proteção adicional dos dados

## 📋 Pré-requisitos

- Python 3.10 ou superior
- `tkinter` instalado (normalmente já vem com o Python)
- `customtkinter`

## 🛠️ Instalação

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

## 📁 Estrutura do projeto

- `app.py` — ponto de entrada da aplicação
- `ui.py` — interface gráfica
- `database.py` — camada de banco de dados
- `database.db` — arquivo SQLite gerado automaticamente
- `requirements.txt` — dependências do projeto

## 💡 Observações

- O cadastro abre em janela própria e, após criar o cliente, essa janela é fechada
- O login também é feito em janela separada do painel do cliente
- Você pode criar contas adicionais pelo painel do cliente
- A transferência é realizada entre contas do mesmo cliente
- CPF e senha são armazenados de forma segura usando hash

## 👤 Autor

Cleverson  
Desenvolvido como simulador educacional de operações bancárias.
