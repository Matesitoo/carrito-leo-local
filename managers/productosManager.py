from models.models import ProductoModel, ProductoUpdateModel

class ProductosManager:
    def addProducto(self, producto: ProductoModel, cursor):
        cursor.execute(
            "INSERT INTO producto (nombre, precio) VALUES (?,?)",
            (producto.nombre, producto.precio),
        )
        cursor.connection.commit()
        return "Producto agregado"

    def getProductos(self, cursor) -> list:
        res = cursor.execute("SELECT * FROM producto").fetchall()
        return [
            {"id_producto": row[0], "nombre": row[1], "precio": row[2]} for row in res
        ]

    def modificarProducto(self, id: int, producto: ProductoUpdateModel, cursor) -> str:
        if producto.nombre and producto.precio:
            cursor.execute(
                "UPDATE producto SET nombre = ?, precio = ? WHERE id_producto = ?",
                (producto.nombre, producto.precio, id)
            )
        elif producto.nombre:
            cursor.execute(
                "UPDATE producto SET nombre = ? WHERE id_producto = ?",
                (producto.nombre, id)
            )
        elif producto.precio:
            cursor.execute(
                "UPDATE producto SET precio = ? WHERE id_producto = ?",
                (producto.precio, id)
            )
        cursor.connection.commit()
        return "Producto modificado"

    def eliminarProducto(self, id: int, cursor) -> str:
        cursor.execute("DELETE FROM producto WHERE id_producto = ?", (id,))
        cursor.connection.commit()
        return "Producto eliminado"