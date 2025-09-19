from models.coleta_dados import ColetaDados
from database import Database

class ColetaDadosDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, coleta: ColetaDados):
        query = "INSERT INTO coleta_dados (funcionario_id, epi_id, data_entrega, data_devolucao) VALUES (%s, %s, %s, %s)"
        values = (coleta.funcionario_id, coleta.epi_id, coleta.data_entrega, coleta.data_devolucao)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM coleta_dados"
        results = self.db.fetch_all(query)
        return [
            ColetaDados(
                id_coleta=row[0],
                funcionario_id=row[1],
                epi_id=row[2],
                data_entrega=row[3],
                data_devolucao=row[4]
            )
            for row in results
        ]
