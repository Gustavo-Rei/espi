from datetime import date

class Funcionario:
    def __init__(self, id_funcionario=None, nome=None, data_efetivacao=None, 
                 biometria=None, senha_hash=None, id_cargo=None, id_area=None):
        self.id_funcionario = id_funcionario
        self.nome = nome
        self.data_efetivacao = data_efetivacao or date.today()
        self.biometria = biometria
        self.senha_hash = senha_hash
        self.id_cargo = id_cargo
        self.id_area = id_area
    
    def __str__(self):
        return f"Funcionário: {self.nome}"