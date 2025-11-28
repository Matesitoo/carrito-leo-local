import sqlite3
import os

class ConexionManager:
    @staticmethod
    def get_connection():
        os.makedirs("data", exist_ok=True)
        connection = sqlite3.connect("data/database.db")
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def get_cursor():
        connection = ConexionManager.get_connection()
        return connection.cursor()

    @staticmethod
    def init_db():
        connection = ConexionManager.get_connection()
        cursor = connection.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cliente (
                id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS producto (
                id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio INTEGER
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pedido (
                id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
                id_producto INTEGER,
                id_cliente INTEGER,
                fecha_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente),
                FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
            )
        """)
        
        cursor.execute("INSERT OR IGNORE INTO cliente (nombre) VALUES ('Juan')")
        cursor.execute("INSERT OR IGNORE INTO cliente (nombre) VALUES ('Gadiel')")
        cursor.execute("INSERT OR IGNORE INTO producto (nombre, precio) VALUES ('Laptop', 1500)")
        cursor.execute("INSERT OR IGNORE INTO producto (nombre, precio) VALUES ('Mouse', 50)")
        
        connection.commit()
        connection.close()