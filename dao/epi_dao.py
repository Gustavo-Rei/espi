from database import Database
from models.epi import Epi

class EpiDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, epi):
        cursor = self.conn.cursor()
        sql = """INSERT INTO epi (id_tipo_epi, ca, fabricante, marca, modelo, tamanho, data_fabricacao, data_validade)
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        val = (
            epi.id_tipo_epi,
            epi.ca,
            epi.fabricante,
            epi.marca,
            epi.modelo,
            epi.tamanho,
            epi.data_fabricacao,
            epi.data_validade
        )
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM epi")
        return cursor.fetchall()