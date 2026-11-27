from Negocio.negocio_pago import cargar_pago, crear_pago, buscar_pago
from Datos.repositorios.repsoitorio_pago import pago_por_estado, guardar_pago, pago_por_id
from Datos.modelos.pago import Pago
from prettytable import PrettyTable

def mostrar_pago():
    tabla_pago = PrettyTable()
    tabla_pago = cargar_pago(tabla_pago)
    print(tabla_pago)

def datos_pago():
    estado = input('Ingrese el estado del pago: ')
    crear_pago(estado.title())

def buscar_pago(estado):
    tabla_pago = PrettyTable()
    tabla_pago = buscar_pago(tabla_pago,estado)
    print(tabla_pago)

def actualizar_pago():
    estado = input('Ingrese el estado del pago: ')
    pago_por_estado(estado)
    id_ingresado = input('Ingrese ID del pago para modificar: ')
    pago = pago_por_id(id_ingresado)
    estado_nuevo = input('Ingrese estado nuevo de tienda (o ENTER para conservar): ')

    
    if estado_nuevo != '':
        pago.estado = estado_nuevo.title()
    respuesta = guardar_pago(pago)
    if respuesta == 1:
        print(f'Estado de pago {pago.estado_nuevo} actualizado con exito')

def eliminar_pago():
    pagito = input('Ingrese el pago a buscar: ')
    buscar_pago(pagito)
    id_ingresado = input('Ingrese id de pago para eliminar: ')
    pago = pago_por_id(id_ingresado)
    pago.habilitado = False
    respuesta = guardar_pago(pago)
    if respuesta == 1:
        print(f'Estado {pago.id_ingresado} eliminado con exito')

