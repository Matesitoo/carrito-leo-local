from models.models import ClienteModel

class ClienteManager:
    def addClient(self, cliente: ClienteModel, cursor):
        cursor.execute(
            "INSERT INTO cliente (nombre) VALUES (?)",
            (cliente.nombre,),
        )
        cursor.connection.commit()
        return "cliente creado"

    def getClientes(self, cursor) -> list:
        res = cursor.execute("SELECT id_cliente,nombre FROM cliente").fetchall()
        return [{"id": row[0], "nombre": row[1]} for row in res]

    def getClienteForId(self, id: int, cursor) -> list:
        res = cursor.execute(
            "SELECT id_cliente,nombre FROM cliente WHERE id_cliente = ?", (id,)
        ).fetchall()
        return [{"id": row[0], "nombre": row[1]} for row in res]

    def modifyClient(self, id: int, updatedClient: ClienteModel, cursor) -> str:
        cursor.execute(
            "UPDATE cliente SET nombre = ? WHERE id_cliente = ?",
            (updatedClient.nombre, id),
        )
        cursor.connection.commit()
        return "Cliente modificado!"

    def deleteClient(self, id: int, cursor) -> str:
        cursor.execute("DELETE FROM cliente WHERE id_cliente = ?", (id,))
        cursor.connection.commit()
        return "Cliente eliminado"