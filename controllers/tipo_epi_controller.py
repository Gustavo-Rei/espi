from models.tipo_epi import TipoEpi
from dao.tipo_epi_dao import TipoEpiDAO

class TipoEpiController:
    def __init__(self, view):
        self.view = view
        self.dao = TipoEpiDAO()

    def cadastrar_tipo_epi(self, nome):
        if not nome:
            self.view.show_error("Preencha o nome do tipo de EPI!")
            return False

        tipo = TipoEpi(nome_tipo=nome)
        self.dao.insert(tipo)
        self.view.show_info("Tipo de EPI cadastrado com sucesso!")
        return True

    def listar_tipos_epi(self):
        return self.dao.select_all()
