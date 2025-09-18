from database import Database
from models.cargo import Cargo

class CargoDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, cargo):
        cursor = self.conn.cursor()
        sql = "INSERT INTO cargo (nome_cargo) VALUES (%s)"
        val = (cargo.nome_cargo,)
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cargo")
        return cursor.fetchall()