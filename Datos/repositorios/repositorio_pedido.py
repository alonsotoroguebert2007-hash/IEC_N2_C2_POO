from Datos.conexion import base_datos
from Datos.modelos.pedido import Pedido

database = base_datos()

def listado_pedido():
    listado_paises = Pedido.select()
    return listado_paises

def obtener_pedido_estado(estado):
    try:
        pedidos = Pedido.select().where(Pedido.estado.contains(estado))
        if pedidos:
            return pedidos
    except Exception as error:
        print(f'Ha ocurrido un error: {error}')

def guardar_pais():
    print('GG')