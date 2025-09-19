from models.epi import Epi
from dao.epi_dao import EpiDAO

class EpiController:
    def __init__(self, view):
        self.view = view
        self.dao = EpiDAO()

    def cadastrar_epi(self, nome, ca, validade):
        if not nome or not ca or not validade:
            self.view.show_error("Preencha todos os campos do EPI!")
            return False

        epi = Epi(nome_epi=nome, ca=ca, validade=validade)
        self.dao.insert(epi)
        self.view.show_info("EPI cadastrado com sucesso!")
        return True

    def listar_epis(self):
        return self.dao.select_all()
