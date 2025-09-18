from database import Database
from models.tipo_epi import TipoEPI

class TipoEPIDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, tipo_epi):
        cursor = self.conn.cursor()
        sql = "INSERT INTO tipo_epi (descricao) VALUES (%s)"
        val = (tipo_epi.descricao,)
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tipo_epi")
        return cursor.fetchall()