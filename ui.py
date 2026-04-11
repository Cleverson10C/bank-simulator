import customtkinter as ctk
from tkinter import messagebox
from database import (
    conectar, autenticar, listar_contas, salvar_cliente, 
    salvar_conta, atualizar_saldo, transferir_saldo
)

# Configurações de tema do customtkinter
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class BancoUI(ctk.CTk):
    """Interface gráfica principal da aplicação bancária."""
    
    def __init__(self):
        """Inicializa a aplicação e oculta a janela principal."""
        super().__init__()
        self.withdraw()  # Oculta a janela raiz
        
        # Conexão com banco de dados
        self.conexao = conectar()
        
        # Variáveis de estado
        self.cliente = None
        self.contas = []
        self.login_window = None
        self.register_window = None
        self.main_window = None
        
        # Abre a janela de login
        self._abrir_login()

    def _abrir_login(self):
        """Cria e exibe a janela de login."""
        # Evita criar múltiplas janelas de login
        if self.login_window and self.login_window.winfo_exists():
            self.login_window.lift()
            return

        self.login_window = ctk.CTkToplevel(self)
        self.login_window.title("Login - Conta Bancária")
        self.login_window.geometry("420x320")
        self.login_window.resizable(False, False)
        self.login_window.protocol("WM_DELETE_WINDOW", self.quit)

        # Título
        ctk.CTkLabel(
            self.login_window, 
            text="Login", 
            font=ctk.CTkFont(size=26, weight="bold")
        ).pack(pady=18)
        
        # Campos de entrada
        self.login_cpf = ctk.CTkEntry(self.login_window, placeholder_text="CPF")
        self.login_senha = ctk.CTkEntry(self.login_window, placeholder_text="Senha", show="*")
        self.login_cpf.pack(pady=8, fill="x", padx=36)
        self.login_senha.pack(pady=8, fill="x", padx=36)

        # Botões
        ctk.CTkButton(
            self.login_window, 
            text="Entrar", 
            command=self._fazer_login
        ).pack(pady=12, padx=36, fill="x")
        
        ctk.CTkButton(
            self.login_window,
            text="Criar nova conta",
            fg_color="#3b8cff",
            command=self._abrir_registro
        ).pack(pady=6, padx=36, fill="x")

    def _abrir_registro(self):
        """Cria e exibe a janela de cadastro de cliente."""
        # Evita criar múltiplas janelas de registro
        if self.register_window and self.register_window.winfo_exists():
            self.register_window.lift()
            return

        self.register_window = ctk.CTkToplevel(self)
        self.register_window.title("Cadastro de Cliente")
        self.register_window.geometry("460x480")
        self.register_window.resizable(False, False)

        # Título
        ctk.CTkLabel(
            self.register_window, 
            text="Cadastro de Cliente e Conta", 
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=12)
        
        # Campos de entrada
        self.registro_nome = ctk.CTkEntry(self.register_window, placeholder_text="Nome")
        self.registro_cpf = ctk.CTkEntry(self.register_window, placeholder_text="CPF")
        self.registro_senha = ctk.CTkEntry(self.register_window, placeholder_text="Senha", show="*")
        self.registro_numero = ctk.CTkEntry(self.register_window, placeholder_text="Número da conta")
        self.registro_tipo = ctk.CTkEntry(self.register_window, placeholder_text="Nome da conta")
        self.registro_agencia = ctk.CTkEntry(self.register_window, placeholder_text="Agência")
        self.registro_saldo = ctk.CTkEntry(self.register_window, placeholder_text="Saldo inicial")

        for widget in (
            self.registro_nome,
            self.registro_cpf,
            self.registro_senha,
            self.registro_numero,
            self.registro_tipo,
            self.registro_agencia,
            self.registro_saldo,
        ):
            widget.pack(pady=6, fill="x", padx=32)

        # Botões
        ctk.CTkButton(
            self.register_window, 
            text="Cadastrar", 
            command=self._registrar_cliente
        ).pack(pady=10, padx=32, fill="x")
        
        ctk.CTkButton(
            self.register_window,
            text="Fechar",
            fg_color="#a3a3a3",
            command=self.register_window.destroy
        ).pack(pady=4, padx=32, fill="x")

    def _abrir_main(self):
        """Cria e exibe o painel principal do cliente."""
        # Evita criar múltiplas janelas de painel
        if self.main_window and self.main_window.winfo_exists():
            self.main_window.lift()
            return

        self.main_window = ctk.CTkToplevel(self)
        self.main_window.title("Painel do Cliente")
        self.main_window.geometry("540x720")
        self.main_window.resizable(False, False)
        self.main_window.protocol("WM_DELETE_WINDOW", self._logout)

        # === SEÇÃO DE CONSULTA E OPERAÇÕES DE SALDO ===
        ctk.CTkLabel(
            self.main_window, 
            text="Painel do Cliente", 
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=12)
        
        # Seleção de conta
        self.conta_combo = ctk.CTkComboBox(self.main_window, values=[], width=380)
        self.conta_combo.pack(pady=10)
        
        # Exibição de saldo
        self.saldo_label = ctk.CTkLabel(
            self.main_window, 
            text="Saldo: R$ 0.00", 
            font=ctk.CTkFont(size=18)
        )
        self.saldo_label.pack(pady=8)

        ctk.CTkButton(
            self.main_window, 
            text="Atualizar saldo", 
            command=self._mostrar_saldo
        ).pack(pady=6)
        
        # Campo de valor para operações
        self.operacao_valor = ctk.CTkEntry(self.main_window, placeholder_text="Valor")
        self.operacao_valor.pack(pady=6, fill="x", padx=72)

        # Botões de operações bancárias
        button_frame = ctk.CTkFrame(self.main_window)
        button_frame.pack(pady=8)
        ctk.CTkButton(button_frame, text="Sacar", command=self._sacar).pack(side="left", padx=8)
        ctk.CTkButton(button_frame, text="Depositar", command=self._depositar).pack(side="left", padx=8)
        ctk.CTkButton(button_frame, text="Transferir", command=self._transferir).pack(side="left", padx=8)

        # === SEÇÃO DE TRANSFERÊNCIA ===
        ctk.CTkFrame(self.main_window, height=2).pack(fill="x", pady=12)
        ctk.CTkLabel(
            self.main_window, 
            text="Transferir para outra conta", 
            font=ctk.CTkFont(size=18)
        ).pack(pady=6)
        
        # Seleção de conta destino
        self.transfer_destino_combo = ctk.CTkComboBox(self.main_window, values=[], width=380)
        self.transfer_destino_combo.pack(pady=8)

        # === SEÇÃO DE CRIAR NOVA CONTA ===
        ctk.CTkFrame(self.main_window, height=2).pack(fill="x", pady=12)
        ctk.CTkLabel(
            self.main_window, 
            text="Adicionar nova conta", 
            font=ctk.CTkFont(size=18)
        ).pack(pady=6)

        self.nova_numero = ctk.CTkEntry(self.main_window, placeholder_text="Número da conta")
        self.nova_nome_conta = ctk.CTkEntry(self.main_window, placeholder_text="Nome da conta")
        self.nova_agencia = ctk.CTkEntry(self.main_window, placeholder_text="Agência")
        self.nova_saldo_inicial = ctk.CTkEntry(self.main_window, placeholder_text="Saldo inicial")

        for widget in (
            self.nova_numero,
            self.nova_nome_conta,
            self.nova_agencia,
            self.nova_saldo_inicial,
        ):
            widget.pack(pady=4, fill="x", padx=72)

        ctk.CTkButton(
            self.main_window, 
            text="Criar conta adicional", 
            command=self._adicionar_conta
        ).pack(pady=10, padx=72, fill="x")
        
        # Botão de logout
        ctk.CTkButton(
            self.main_window, 
            text="Logout", 
            fg_color="#d13f3f", 
            command=self._logout
        ).pack(pady=8, padx=72, fill="x")

        # Carrega as contas do cliente
        self._carregar_contas()

    def _fazer_login(self):
        """Autentica o usuário e abre o painel principal."""
        cpf = self.login_cpf.get().strip()
        senha = self.login_senha.get().strip()
        
        # Validação de campos vazios
        if not cpf or not senha:
            messagebox.showwarning("Aviso", "Informe CPF e senha.")
            return
        
        # Autentica o cliente
        cliente = autenticar(self.conexao, cpf, senha)
        if not cliente:
            messagebox.showerror("Erro", "CPF ou senha inválidos.")
            return

        # Armazena dados do cliente e fecha login
        self.cliente = cliente
        self.login_window.destroy()
        self._abrir_main()

    def _registrar_cliente(self):
        """Cadastra um novo cliente e sua primeira conta."""
        # Coleta dados do formulário
        nome = self.registro_nome.get().strip()
        cpf = self.registro_cpf.get().strip()
        senha = self.registro_senha.get().strip()
        numero = self.registro_numero.get().strip()
        tipo = self.registro_tipo.get().strip()
        agencia = self.registro_agencia.get().strip()
        saldo_text = self.registro_saldo.get().strip()

        # Validação de campos vazios
        if not (nome and cpf and senha and numero and tipo and agencia and saldo_text):
            messagebox.showwarning("Aviso", "Preencha todos os campos.")
            return
        
        # Validação de saldo
        try:
            saldo = float(saldo_text)
            if saldo < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Aviso", "Saldo inicial inválido.")
            return

        # Tenta registrar cliente e conta
        try:
            cliente_id = salvar_cliente(self.conexao, nome, cpf, senha)
            salvar_conta(self.conexao, numero, tipo, agencia, saldo, cliente_id)
        except Exception as exc:
            messagebox.showerror("Erro", str(exc))
            return

        messagebox.showinfo("Sucesso", "Cliente e conta cadastrados com sucesso.")
        self.register_window.destroy()

    def _carregar_contas(self):
        """Carrega as contas do cliente logado e atualiza os combos."""
        # Busca contas no banco
        self.contas = [dict(row) for row in listar_contas(self.conexao, self.cliente["id"])]
        
        # Formata para exibição
        valores = [f"{conta['nome_conta']} ({conta['numero_conta']})" for conta in self.contas]
        
        # Atualiza combos de seleção
        self.conta_combo.configure(values=valores)
        self.transfer_destino_combo.configure(values=valores)
        
        if valores:
            self.conta_combo.set(valores[0])
            # Define segunda conta como destino se existir
            self.transfer_destino_combo.set(valores[1] if len(valores) > 1 else valores[0])
            self._mostrar_saldo()
        else:
            self.conta_combo.set("")
            self.transfer_destino_combo.set("")
            self.saldo_label.configure(text="Saldo: R$ 0.00")

    def _obter_conta_selecionada(self):
        """Retorna a conta atualmente selecionada no combo."""
        selecao = self.conta_combo.get()
        for conta in self.contas:
            if f"{conta['nome_conta']} ({conta['numero_conta']})" == selecao:
                return conta
        return None

    def _obter_conta_destino(self):
        """Retorna a conta de destino selecionada para transferência."""
        selecao = self.transfer_destino_combo.get()
        for conta in self.contas:
            if f"{conta['nome_conta']} ({conta['numero_conta']})" == selecao:
                return conta
        return None

    def _mostrar_saldo(self):
        """Exibe o saldo da conta selecionada."""
        conta = self._obter_conta_selecionada()
        if not conta:
            messagebox.showwarning("Aviso", "Selecione uma conta.")
            return
        self.saldo_label.configure(text=f"Saldo: R$ {conta['saldo']:.2f}")

    def _depositar(self):
        """Realiza um depósito na conta selecionada."""
        conta = self._obter_conta_selecionada()
        if not conta:
            messagebox.showwarning("Aviso", "Selecione uma conta.")
            return
        
        # Valida e converte valor
        try:
            valor = float(self.operacao_valor.get().strip())
            if valor <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Aviso", "Valor de depósito inválido.")
            return
        
        # Atualiza saldo
        conta["saldo"] += valor
        atualizar_saldo(self.conexao, conta["numero_conta"], conta["saldo"])
        self.operacao_valor.delete(0, "end")
        
        # Recarrega dados e exibe mensagem
        self._carregar_contas()
        messagebox.showinfo("Sucesso", f"Depósito de R$ {valor:.2f} realizado.")

    def _sacar(self):
        """Realiza um saque da conta selecionada."""
        conta = self._obter_conta_selecionada()
        if not conta:
            messagebox.showwarning("Aviso", "Selecione uma conta.")
            return
        
        # Valida e converte valor
        try:
            valor = float(self.operacao_valor.get().strip())
            if valor <= 0 or valor > conta["saldo"]:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Aviso", "Valor de saque inválido ou saldo insuficiente.")
            return
        
        # Atualiza saldo
        conta["saldo"] -= valor
        atualizar_saldo(self.conexao, conta["numero_conta"], conta["saldo"])
        self.operacao_valor.delete(0, "end")
        
        # Recarrega dados e exibe mensagem
        self._carregar_contas()
        messagebox.showinfo("Sucesso", f"Saque de R$ {valor:.2f} realizado.")

    def _transferir(self):
        """Realiza uma transferência entre contas do cliente."""
        origem = self._obter_conta_selecionada()
        destino = self._obter_conta_destino()
        
        # Validação de contas selecionadas
        if not origem or not destino:
            messagebox.showwarning("Aviso", "Selecione conta de origem e destino.")
            return
        
        # Validação de contas diferentes
        if origem["numero_conta"] == destino["numero_conta"]:
            messagebox.showwarning("Aviso", "Conta de origem e destino devem ser diferentes.")
            return
        
        # Valida e converte valor
        try:
            valor = float(self.operacao_valor.get().strip())
            if valor <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Aviso", "Valor de transferência inválido.")
            return

        # Realiza transferência
        try:
            transferir_saldo(
                self.conexao, 
                origem["numero_conta"], 
                destino["numero_conta"], 
                valor
            )
        except Exception as exc:
            messagebox.showerror("Erro", str(exc))
            return

        self.operacao_valor.delete(0, "end")
        
        # Recarrega dados e exibe mensagem
        self._carregar_contas()
        messagebox.showinfo("Sucesso", f"Transferência de R$ {valor:.2f} realizada.")

    def _adicionar_conta(self):
        """Cria uma nova conta para o cliente logado."""
        # Coleta dados do formulário
        numero = self.nova_numero.get().strip()
        nome_conta = self.nova_nome_conta.get().strip()
        agencia = self.nova_agencia.get().strip()
        saldo_text = self.nova_saldo_inicial.get().strip()

        # Validação de campos vazios
        if not (numero and nome_conta and agencia and saldo_text):
            messagebox.showwarning("Aviso", "Preencha todos os campos da nova conta.")
            return
        
        # Validação de saldo
        try:
            saldo = float(saldo_text)
            if saldo < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Aviso", "Saldo inicial inválido.")
            return

        # Tenta criar conta
        try:
            salvar_conta(self.conexao, numero, nome_conta, agencia, saldo, self.cliente["id"])
        except Exception as exc:
            messagebox.showerror("Erro", str(exc))
            return

        # Limpa formulário
        self.nova_numero.delete(0, "end")
        self.nova_nome_conta.delete(0, "end")
        self.nova_agencia.delete(0, "end")
        self.nova_saldo_inicial.delete(0, "end")
        
        # Recarrega dados e exibe mensagem
        self._carregar_contas()
        messagebox.showinfo("Sucesso", "Conta adicional criada com sucesso.")

    def _logout(self):
        """Realiza logout e retorna à tela de login."""
        # Fecha painel
        if self.main_window and self.main_window.winfo_exists():
            self.main_window.destroy()
        
        # Limpa dados do cliente
        self.cliente = None
        self.contas = []
        
        # Retorna ao login
        self._abrir_login()