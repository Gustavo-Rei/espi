from models.area import Area
from dao.area_dao import AreaDAO

class AreaController:
    def __init__(self, view):
        self.view = view
        self.dao = AreaDAO()

    def cadastrar_area(self, nome):
        if not nome:
            self.view.show_error("Preencha o nome da área!")
            return False

        area = Area(nome_area=nome)
        self.dao.insert(area)
        self.view.show_info("Área cadastrada com sucesso!")
        return True

    def listar_areas(self):
        return self.dao.select_all()
