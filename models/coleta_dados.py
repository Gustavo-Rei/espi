from datetime import datetime

class ColetaDados:
    def __init__(self, id_coleta=None, id_funcionario=None, id_epi=None, 
                 data_evento=None, tipo_evento=None):
        self.id_coleta = id_coleta
        self.id_funcionario = id_funcionario
        self.id_epi = id_epi
        self.data_evento = data_evento or datetime.now()
        self.tipo_evento = tipo_evento  # 'retirada' ou 'devolucao'
    
    def __str__(self):
        return f"Coleta: {self.tipo_evento} em {self.data_evento}"