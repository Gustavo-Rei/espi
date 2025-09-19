from models.funcionario import Funcionario
from database import Database

class FuncionarioDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, funcionario: Funcionario):
        query = "INSERT INTO funcionario (nome_funcionario, cargo_id, area_id) VALUES (%s, %s, %s)"
        values = (funcionario.nome_funcionario, funcionario.cargo_id, funcionario.area_id)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM funcionario"
        results = self.db.fetch_all(query)
        return [
            Funcionario(id_funcionario=row[0], nome_funcionario=row[1], cargo_id=row[2], area_id=row[3])
            for row in results
        ]
