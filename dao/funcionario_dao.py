from database import Database
from models.funcionario import Funcionario
import hashlib

class FuncionarioDAO:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.get_connection()
    
    def insert(self, funcionario):
        cursor = self.conn.cursor()
        sql = """INSERT INTO funcionario (nome, data_efetivacao, biometria, senha_hash, id_cargo, id_area)
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        
        # Hash da senha (simplificado)
        senha_hash = hashlib.sha256(funcionario.senha_hash.encode()).hexdigest()
        
        val = (
            funcionario.nome,
            funcionario.data_efetivacao,
            funcionario.biometria,
            senha_hash,
            funcionario.id_cargo,
            funcionario.id_area
        )
        cursor.execute(sql, val)
        self.conn.commit()
        return cursor.lastrowid
    
    def select_all(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM funcionario")
        return cursor.fetchall()