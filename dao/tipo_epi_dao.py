from models.tipo_epi import TipoEpi
from database import Database

class TipoEpiDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, tipo_epi: TipoEpi):
        query = "INSERT INTO tipo_epi (descricao) VALUES (%s)"
        values = (tipo_epi.descricao,)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM tipo_epi"
        results = self.db.fetch_all(query)
        return [TipoEpi(id_tipo_epi=row[0], descricao=row[1]) for row in results]
