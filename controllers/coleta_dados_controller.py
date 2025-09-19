from models.coleta_dados import ColetaDados
from dao.coleta_dados_dao import ColetaDadosDAO

class ColetaDadosController:
    def __init__(self, view):
        self.view = view
        self.dao = ColetaDadosDAO()

    def cadastrar_coleta(self, funcionario_id, epi_id, data_entrega, data_devolucao=None):
        if not funcionario_id or not epi_id or not data_entrega:
            self.view.show_error("Preencha os campos obrigatórios da coleta!")
            return False

        coleta = ColetaDados(
            funcionario_id=funcionario_id,
            epi_id=epi_id,
            data_entrega=data_entrega,
            data_devolucao=data_devolucao
        )
        self.dao.insert(coleta)
        self.view.show_info("Coleta de dados cadastrada com sucesso!")
        return True

    def listar_coletas(self):
        return self.dao.select_all()
