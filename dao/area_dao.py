from database import Database
from models.area import Area

class AreaDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, area):
        cursor = self.conn.cursor()
        sql = "INSERT INTO area (nome_area) VALUES (%s)"
        val = (area.nome_area,)
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM area")
        return cursor.fetchall()