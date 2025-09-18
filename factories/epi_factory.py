from models.epi import EPI

class EPIFactory:
    @staticmethod
    def criar_epi(id, nome, ca, validade):
        if not nome or len(nome.strip()) == 0:
            raise ValueError("Nome do EPI não pode ser vazio")
        if not ca or len(ca.strip()) == 0:
            raise ValueError("CA do EPI é obrigatório")
        if validade is None:
            raise ValueError("Validade do EPI deve ser informada")

        return EPI(id, nome, ca, validade)
