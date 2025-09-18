from database import Database
from models.coleta_dados import ColetaDados

class ColetaDadosDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, coleta):
        cursor = self.conn.cursor()
        sql = """INSERT INTO coleta_dados (id_funcionario, id_epi, data_evento, tipo_evento)
                 VALUES (%s, %s, %s, %s)"""
        val = (
            coleta.id_funcionario,
            coleta.id_epi,
            coleta.data_evento,
            coleta.tipo_evento
        )
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM coleta_dados")
        return cursor.fetchall()