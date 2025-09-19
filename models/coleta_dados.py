class ColetaDados:
    def __init__(self, id_coleta=None, funcionario_id=None, epi_id=None, data_entrega=None, data_devolucao=None):
        self.id_coleta = id_coleta
        self.funcionario_id = funcionario_id
        self.epi_id = epi_id
        self.data_entrega = data_entrega
        self.data_devolucao = data_devolucao

    def __str__(self):
        return f"Coleta - Func: {self.funcionario_id}, EPI: {self.epi_id}, Entrega: {self.data_entrega}"
