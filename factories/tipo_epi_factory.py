from models.tipo_epi import TipoEPI

class TipoEPIFactory:
    @staticmethod
    def criar_tipo_epi(id, descricao):
        if not descricao or len(descricao.strip()) == 0:
            raise ValueError("Descrição do Tipo de EPI não pode ser vazia")
        return TipoEPI(id, descricao)
