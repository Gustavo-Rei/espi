from models.funcionario import Funcionario

class FuncionarioFactory:
    @staticmethod
    def criar_funcionario(id, nome, cargo_id, area_id):
        if not nome or len(nome.strip()) == 0:
            raise ValueError("Nome do funcionário não pode ser vazio")
        if cargo_id is None:
            raise ValueError("Funcionário deve ter um cargo")
        if area_id is None:
            raise ValueError("Funcionário deve pertencer a uma área")

        return Funcionario(id, nome, cargo_id, area_id)
