class Epi:
    def __init__(self, id_epi=None, nome_epi=None, ca=None, validade=None, tipo_id=None):
        self.id_epi = id_epi
        self.nome_epi = nome_epi
        self.ca = ca
        self.validade = validade
        self.tipo_id = tipo_id

    def __str__(self):
        return f"EPI: {self.nome_epi} (CA: {self.ca})"
