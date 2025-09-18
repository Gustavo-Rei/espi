from models.area import Area

class AreaFactory:
    @staticmethod
    def criar_area(id, nome):
        if not nome or len(nome.strip()) == 0:
            raise ValueError("Nome da área não pode ser vazio")
        return Area(id, nome)
