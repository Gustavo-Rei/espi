from models.coleta_dados import ColetaDados

class ColetaDadosFactory:
    @staticmethod
    def criar_coleta(id, funcionario_id, epi_id, data_entrega, data_devolucao=None):
        if funcionario_id is None:
            raise ValueError("Coleta deve estar vinculada a um funcionário")
        if epi_id is None:
            raise ValueError("Coleta deve estar vinculada a um EPI")
        if data_entrega is None:
            raise ValueError("Data de entrega é obrigatória")

        return ColetaDados(id, funcionario_id, epi_id, data_entrega, data_devolucao)
