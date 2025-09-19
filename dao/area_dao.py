from models.area import Area
from database import Database

class AreaDAO:
    def __init__(self):
        self.db = Database()

    def insert(self, area: Area):
        query = "INSERT INTO area (nome_area) VALUES (%s)"
        values = (area.nome_area,)
        self.db.execute_query(query, values)

    def select_all(self):
        query = "SELECT * FROM area"
        results = self.db.fetch_all(query)
        return [Area(id_area=row[0], nome_area=row[1]) for row in results]
