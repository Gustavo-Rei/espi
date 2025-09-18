from datetime import date

class Epi:
    def __init__(self, id_epi=None, id_tipo_epi=None, ca=None, fabricante=None, 
                 marca=None, modelo=None, tamanho=None, data_fabricacao=None, data_validade=None):
        self.id_epi = id_epi
        self.id_tipo_epi = id_tipo_epi
        self.ca = ca
        self.fabricante = fabricante
        self.marca = marca
        self.modelo = modelo
        self.tamanho = tamanho
        self.data_fabricacao = data_fabricacao or date.today()
        self.data_validade = data_validade or date.today()
    
    def __str__(self):
        return f"EPI: {self.modelo} - CA: {self.ca}"