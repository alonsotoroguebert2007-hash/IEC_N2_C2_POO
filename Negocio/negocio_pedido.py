from prettytable import PrettyTable
from Datos.modelos.pedido import Pedido
from Datos.repositorios.repositorio_pedido import obtener_pedido_estado

def buscar_pedido(tabla: PrettyTable,estado):
    pedidos = obtener_pedido_estado(estado)
    tabla.field_names = ['Id','Estado','Fecha','id_tienda','id_usuario']

    if pedidos:
        for pedido in pedidos:
            tabla.add_row([pedido.id_pedido, pedido.estado, pedido.fecha, pedido.id_tienda, pedido.id_usuario])

    return tabla