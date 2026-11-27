from Datos.repositorios.repsoitorio_pago import listado_pagos, guardar_pago, pago_por_estado
from prettytable import PrettyTable
from Datos.modelos.pago import Pago


def cargar_pago(tabla: PrettyTable):
    pagos = listado_pagos()
    tabla.field_names = ['id', 'nombre', 'correo', 'telefono']

    if pagos:
        for pago in pagos:
            tabla.add_row([pago.id_tienda, pago.nombre, pago.correo, pago.telefono])

    return tabla  

def buscar_pago(tabla: PrettyTable,estado):
    pagos = pago_por_estado(estado)
    tabla.field_names = ['id', 'nombre', 'correo', 'telefono']

    if pagos:
            for pago in pagos:
                tabla.add_row([pago.id_tienda, pago.nombre, pago.correo, pago.telefono])
    
    return tabla  

def crear_pago(estado):
     nuevo_pago = Pago()
     nuevo_pago.estado = estado
     pago = guardar_pago(nuevo_pago)
     if pago == 1:
          print(f'Se ha guardado el estado del pago {nuevo_pago.estado} con ID {nuevo_pago.id_pago}')
                                                              