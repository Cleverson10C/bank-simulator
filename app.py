"""
Aplicação de Conta Bancária
Ponto de entrada da aplicação com interface gráfica
"""

from ui import BancoUI

if __name__ == "__main__":
    # Cria e inicia a aplicação
    app = BancoUI()
    app.mainloop()