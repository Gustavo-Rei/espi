from models.funcionario import Funcionario
from dao.funcionario_dao import FuncionarioDAO

class FuncionarioController:
    def __init__(self, view):
        self.view = view
        self.dao = FuncionarioDAO()

    def cadastrar_funcionario(self, nome, cargo_id, area_id):
        if not nome or not cargo_id or not area_id:
            self.view.show_error("Preencha todos os campos do funcionário!")
            return False

        funcionario = Funcionario(nome_funcionario=nome, cargo_id=cargo_id, area_id=area_id)
        self.dao.insert(funcionario)
        self.view.show_info("Funcionário cadastrado com sucesso!")
        return True

    def listar_funcionarios(self):
        return self.dao.select_all()
