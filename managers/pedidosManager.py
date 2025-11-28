from models.models import PedidoModel

class PedidosManager:
    def getPedidos(self, cursor) -> list:
        res = cursor.execute(
            "SELECT pedido.id_pedido, producto.nombre, producto.precio, cliente.nombre FROM pedido INNER JOIN cliente ON pedido.id_cliente = cliente.id_cliente INNER JOIN producto ON pedido.id_producto = producto.id_producto"
        ).fetchall()
        return [
            {"id_pedido": row[0], "producto": row[1], "precio": row[2], "cliente": row[3]} for row in res
        ]

    def getPedidoForId(self, id: int, cursor) -> list:
        res = cursor.execute(
            "SELECT producto.nombre, producto.precio, cliente.nombre FROM pedido INNER JOIN cliente ON pedido.id_cliente = cliente.id_cliente INNER JOIN producto ON pedido.id_producto=producto.id_producto WHERE pedido.id_pedido = ?",
            (id,),
        ).fetchall()
        return [
            {"producto": row[0], "precio": row[1], "cliente": row[2]} for row in res
        ]

    def getPedidoForCliente(self, nombre: str, cursor) -> list | str:
        idCliente = cursor.execute(
            "SELECT id_cliente FROM cliente WHERE nombre = (?)", (nombre,)
        ).fetchone()
        if idCliente:
            res = cursor.execute(
                "SELECT producto.nombre, producto.precio, cliente.nombre FROM pedido INNER JOIN cliente ON pedido.id_cliente = cliente.id_cliente INNER JOIN producto ON pedido.id_producto = producto.id_producto WHERE pedido.id_cliente = ?",
                (idCliente[0],),
            ).fetchall()
            return [
                {"producto": row[0], "precio": row[1], "cliente": row[2]} for row in res
            ]
        else:
            return "Error, usuario no encontrado"

    def addPedido(self, pedido: PedidoModel, cursor):
        cursor.execute(
            "INSERT INTO pedido (id_producto, id_cliente) VALUES (?,?)",
            (pedido.id_producto, pedido.id_cliente),
        )
        cursor.connection.commit()
        return "pedido agregado"

    def getTotalPedido(self, id_pedido: int, cursor):
        res = cursor.execute(
            "SELECT SUM(producto.precio) FROM pedido INNER JOIN producto ON pedido.id_producto = producto.id_producto WHERE pedido.id_pedido = ?",
            (id_pedido,)
        ).fetchone()
        return {"total": res[0] if res[0] else 0}

    def getPedidosPorFecha(self, fecha: str, cursor):
        res = cursor.execute(
            "SELECT producto.nombre, producto.precio, cliente.nombre, pedido.fecha_pedido FROM pedido INNER JOIN cliente ON pedido.id_cliente = cliente.id_cliente INNER JOIN producto ON pedido.id_producto = producto.id_producto WHERE DATE(pedido.fecha_pedido) = ?",
            (fecha,)
        ).fetchall()
        return [
            {"producto": row[0], "precio": row[1], "cliente": row[2], "fecha": row[3]} for row in res
        ]