from Datos.conexion import base_datos
from Datos.modelos.pago import Pago
from auxiliares.auxiliar import mensaje_error_orm

database = base_datos

def listado_pago_habilitado():
    pago = Pago.select().where(Pago.habilitado == True)
    return pago

def listado_pagos_deshabilitados():
    pago = Pago.select().where(Pago.habilitado == False)
    return pago

def listado_pagos():
    pago = Pago.select()
    return pago

def guardar_pago(pago: Pago):
    try:
        pago_nuevo = pago.save()
        return pago_nuevo
    except Exception as error:
        print(f'{mensaje_error_orm} {error}')

def pago_por_estado(pago_estado):
    try:
     pago = Pago.select().where(Pago.nombre.contains(pago_estado), Pago.habilitado == True)
     if pago:
         return pago
    except Exception as error:
        print(f'Ha ocurrido un error {error}')

def pago_por_id(id):
    try:
        pago = Pago[id]
        if pago:
            return pago
    except Exception as error:
        print(f'Ha ocurrido un error {error}')