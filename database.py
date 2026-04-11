import sqlite3
import hashlib
import hmac
import secrets
import re
from pathlib import Path

# Caminho do banco de dados
DB_PATH = Path(__file__).parent / "database.db"

def conectar():
    """Conecta ao banco de dados SQLite e cria as tabelas se não existirem."""
    conexao = sqlite3.connect(DB_PATH, check_same_thread=False)
    conexao.row_factory = sqlite3.Row
    _criar_tabelas(conexao)
    return conexao

def _criar_tabelas(conexao):
    """Cria as tabelas de clientes e contas se não existirem."""
    with conexao:
        # Tabela de clientes com CPF hasheado
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL
            )
        """)
        # Tabela de contas bancárias
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS contas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_conta TEXT NOT NULL UNIQUE,
                nome_conta TEXT NOT NULL,
                agencia TEXT NOT NULL,
                saldo REAL NOT NULL,
                cliente_id INTEGER NOT NULL,
                FOREIGN KEY(cliente_id) REFERENCES clientes(id)
            )
        """)

def salvar_cliente(conexao, nome, cpf, senha):
    """Cadastra um novo cliente com CPF e senha hasheados."""
    cpf_normalizado = _normalizar_cpf(cpf)
    cpf_hash = _gerar_hash_cpf(cpf_normalizado)
    
    # Verifica se CPF já está cadastrado
    if _buscar_cliente_por_cpf(conexao, cpf_normalizado) is not None:
        raise ValueError("CPF já cadastrado.")
    
    senha_hash = _gerar_hash_senha(senha)
    with conexao:
        cursor = conexao.execute(
            "INSERT INTO clientes (nome, cpf, senha) VALUES (?, ?, ?)",
            (nome, cpf_hash, senha_hash)
        )
    return cursor.lastrowid

def salvar_conta(conexao, numero_conta, nome_conta, agencia, saldo, cliente_id):
    """Cria uma nova conta bancária para um cliente."""
    with conexao:
        conexao.execute(
            "INSERT INTO contas (numero_conta, nome_conta, agencia, saldo, cliente_id) VALUES (?, ?, ?, ?, ?)",
            (numero_conta, nome_conta, agencia, saldo, cliente_id)
        )

def autenticar(conexao, cpf, senha):
    """Autentica um cliente verificando CPF e senha."""
    cliente = _buscar_cliente_por_cpf(conexao, cpf)
    if cliente is None:
        return None
    
    senha_armazenada = cliente["senha"]
    if _verificar_senha(senha, senha_armazenada):
        return cliente
    return None

def listar_contas(conexao, cliente_id):
    """Retorna todas as contas de um cliente."""
    return conexao.execute(
        "SELECT numero_conta, nome_conta, agencia, saldo FROM contas WHERE cliente_id = ?",
        (cliente_id,)
    ).fetchall()

def atualizar_saldo(conexao, numero_conta, novo_saldo):
    """Atualiza o saldo de uma conta."""
    with conexao:
        conexao.execute(
            "UPDATE contas SET saldo = ? WHERE numero_conta = ?",
            (novo_saldo, numero_conta)
        )

def transferir_saldo(conexao, conta_origem, conta_destino, valor):
    """Realiza uma transferência de saldo entre duas contas com validações."""
    # Validação de valor positivo
    if valor <= 0:
        raise ValueError("Valor de transferência deve ser positivo.")
    
    # Busca as contas
    origem = _buscar_conta_por_numero(conexao, conta_origem)
    destino = _buscar_conta_por_numero(conexao, conta_destino)
    
    # Validações de contas
    if origem is None:
        raise ValueError("Conta de origem não encontrada.")
    if destino is None:
        raise ValueError("Conta de destino não encontrada.")
    if origem["numero_conta"] == destino["numero_conta"]:
        raise ValueError("Conta de origem e destino devem ser diferentes.")
    if origem["saldo"] < valor:
        raise ValueError("Saldo insuficiente na conta de origem.")
    
    # Calcula novos saldos
    novo_saldo_origem = origem["saldo"] - valor
    novo_saldo_destino = destino["saldo"] + valor
    
    # Realiza a transferência
    with conexao:
        conexao.execute(
            "UPDATE contas SET saldo = ? WHERE numero_conta = ?",
            (novo_saldo_origem, conta_origem)
        )
        conexao.execute(
            "UPDATE contas SET saldo = ? WHERE numero_conta = ?",
            (novo_saldo_destino, conta_destino)
        )

def _buscar_conta_por_numero(conexao, numero_conta):
    """Busca uma conta pelo número."""
    return conexao.execute(
        "SELECT * FROM contas WHERE numero_conta = ?",
        (numero_conta,)
    ).fetchone()

def _buscar_cliente_por_cpf(conexao, cpf):
    """Busca um cliente pelo CPF (normalizado e hasheado)."""
    cpf_normalizado = _normalizar_cpf(cpf)
    cpf_hash = _gerar_hash_cpf(cpf_normalizado)
    return conexao.execute("SELECT * FROM clientes WHERE cpf = ?", (cpf_hash,)).fetchone()

def _normalizar_cpf(cpf):
    """Remove caracteres especiais do CPF."""
    return re.sub(r"\D", "", cpf or "")

def _gerar_hash_senha(senha):
    """Gera um hash seguro da senha usando PBKDF2."""
    iteracoes = 120000
    salt = secrets.token_bytes(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, iteracoes)
    return f"pbkdf2_sha256${iteracoes}${salt.hex()}${hash_bytes.hex()}"

def _verificar_senha(senha_informada, senha_armazenada):
    """Verifica se a senha informada corresponde ao hash armazenado."""
    if not senha_armazenada or not senha_armazenada.startswith("pbkdf2_sha256$"):
        return False
    try:
        _, iteracoes, salt_hex, hash_hex = senha_armazenada.split("$", 3)
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
        hash_informado = hashlib.pbkdf2_hmac(
            "sha256",
            senha_informada.encode("utf-8"),
            salt,
            int(iteracoes),
        )
        # Comparação segura contra timing attacks
        return hmac.compare_digest(hash_informado, hash_esperado)
    except (ValueError, TypeError):
        return False

def _gerar_hash_cpf(cpf):
    """Gera um hash do CPF para armazenamento seguro."""
    return hashlib.sha256(cpf.encode("utf-8")).hexdigest()