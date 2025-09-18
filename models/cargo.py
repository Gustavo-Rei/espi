class Cargo:
    def __init__(self, id_cargo=None, nome_cargo=None):
        self.id_cargo = id_cargo
        self.nome_cargo = nome_cargo
    
    def __str__(self):
        return f"Cargo: {self.nome_cargo}"