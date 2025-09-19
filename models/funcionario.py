class Funcionario:
    def __init__(self, id_funcionario=None, nome_funcionario=None, cargo_id=None, area_id=None):
        self.id_funcionario = id_funcionario
        self.nome_funcionario = nome_funcionario
        self.cargo_id = cargo_id
        self.area_id = area_id

    def __str__(self):
        return f"Funcionário: {self.nome_funcionario}"
