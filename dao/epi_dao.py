from models.epi import Epi
from database import Database

class EpiDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, epi: Epi):
        query = "INSERT INTO epi (nome_epi, ca, validade, tipo_id) VALUES (%s, %s, %s, %s)"
        values = (epi.nome_epi, epi.ca, epi.validade, epi.tipo_id)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM epi"
        results = self.db.fetch_all(query)
        return [
            Epi(id_epi=row[0], nome_epi=row[1], ca=row[2], validade=row[3], tipo_id=row[4])
            for row in results
        ]
