from fastapi import APIRouter, Depends
from managers.clientesManager import ClienteManager
from managers.conexionManager import ConexionManager
from models.models import ClienteModel

router = APIRouter(prefix="/clientes", tags=["Clientes routes"])
clientManager = ClienteManager()

def getCursor():
    cursor = ConexionManager.get_cursor()
    try:
        yield cursor
    finally:
        cursor.connection.close()

@router.get("/obtener_clientes")
def getClientes(cursor = Depends(getCursor)):
    res = clientManager.getClientes(cursor)
    return res

@router.get("/obtener_cliente/{id}")
def getClienteForId(id: int, cursor = Depends(getCursor)):
    res = clientManager.getClienteForId(id, cursor)
    return res

@router.post("/crear_cliente")
def postCliente(cliente: ClienteModel, cursor = Depends(getCursor)):
    res = clientManager.addClient(cliente, cursor)
    return {"msg": res}

@router.put("/modificar_cliente/{id}")
def putCliente(id: int, clienteUpdated: ClienteModel, cursor = Depends(getCursor)):
    res = clientManager.modifyClient(id, clienteUpdated, cursor)
    return {"msg": res}

@router.delete("/eliminar_cliente/{id}")
def deleteCliente(id: int, cursor = Depends(getCursor)):
    res = clientManager.deleteClient(id, cursor)
    return {"msg": res}