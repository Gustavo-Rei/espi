class Area:
    def __init__(self, id_area=None, nome_area=None):
        self.id_area = id_area
        self.nome_area = nome_area
    
    def __str__(self):
        return f"Área: {self.nome_area}"