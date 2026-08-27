class Cliente:
    # __init__ eh chamado classe construtor
    def __init__(self, nome: str, senha: str, cpf: str):
      self.nome = nome  
      self.senha = senha
      self.cpf = cpf
      self.contas = [] # lista de contas do cliente

    def adicionar_conta(self, conta):
       self.contas.append(conta)

    def depositar_em_conta(self, codigo_conta: str, valor: float):
       for conta in self.contas:
          if conta.codigo == codigo_conta:
             conta.saldo += valor
             return True
       return False

    def sacar_dinheiro(self, codigo_conta: str, valor: float):
       for conta in self.contas:
          if conta.codigo == codigo_conta:
             if conta.saldo >= valor:
              conta.saldo = valor - conta.saldo
             return True
       return False
    
    def __str__(self):
       return f"Cliente: {self.nome}, Senha: {self.senha}, Cpf: {self.cpf}"
