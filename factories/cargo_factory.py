from models.cargo import Cargo

class CargoFactory:
    @staticmethod
    def criar_cargo(id, nome):
        if not nome or len(nome.strip()) == 0:
            raise ValueError("Nome do cargo não pode ser vazio")
        return Cargo(id, nome)
