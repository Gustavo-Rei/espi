import mysql.connector
from mysql.connector import Error

class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                database='espi',
                user='root',  # Altere conforme necessário
                password=''   # Altere conforme necessário
            )
            if self.connection.is_connected():
                print("Conexão ao MySQL bem-sucedida")
        except Error as e:
            print(f"Erro ao conectar ao MySQL: {e}")
    
    def get_connection(self):
        return self.connection
    
    def close_connection(self):
        if self.connection.is_connected():
            self.connection.close()
            print("Conexão ao MySQL fechada")