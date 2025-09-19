from models.cargo import Cargo
from database import Database

class CargoDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, cargo: Cargo):
        query = "INSERT INTO cargo (nome_cargo) VALUES (%s)"
        values = (cargo.nome_cargo,)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM cargo"
        results = self.db.fetch_all(query)
        return [Cargo(id_cargo=row[0], nome_cargo=row[1]) for row in results]
