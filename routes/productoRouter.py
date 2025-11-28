from fastapi import APIRouter, Depends
from managers.conexionManager import ConexionManager
from managers.productosManager import ProductosManager
from models.models import ProductoModel, ProductoUpdateModel

ProdManager = ProductosManager()
router = APIRouter(prefix="/productos", tags=["Productos router"])

def getCursor():
    cursor = ConexionManager.get_cursor()
    try:
        yield cursor
    finally:
        cursor.connection.close()

@router.get("/obtener_productos")
def getProductos(cursor = Depends(getCursor)):
    res = ProdManager.getProductos(cursor)
    return res

@router.post("/crear_productos")
def postProductos(producto: ProductoModel, cursor = Depends(getCursor)):
    res = ProdManager.addProducto(producto, cursor)
    return {"msg": res}

@router.put("/modificar_producto/{id}")
def modificarProducto(id: int, producto: ProductoUpdateModel, cursor = Depends(getCursor)):
    res = ProdManager.modificarProducto(id, producto, cursor)
    return {"msg": res}

@router.delete("/eliminar_producto/{id}")
def eliminarProducto(id: int, cursor = Depends(getCursor)):
    res = ProdManager.eliminarProducto(id, cursor)
    return {"msg": res}