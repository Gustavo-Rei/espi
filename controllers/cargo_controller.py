from models.cargo import Cargo
from dao.cargo_dao import CargoDAO

class CargoController:
    def __init__(self, view):
        self.view = view
        self.dao = CargoDAO()

    def cadastrar_cargo(self, nome):
        if not nome:
            self.view.show_error("Preencha o nome do cargo!")
            return False

        cargo = Cargo(nome_cargo=nome)
        self.dao.insert(cargo)
        self.view.show_info("Cargo cadastrado com sucesso!")
        return True

    def listar_cargos(self):
        return self.dao.select_all()
