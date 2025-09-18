class TipoEPI:
    def __init__(self, id_tipo_epi=None, descricao=None):
        self.id_tipo_epi = id_tipo_epi
        self.descricao = descricao
    
    def __str__(self):
        return f"Tipo EPI: {self.descricao}"