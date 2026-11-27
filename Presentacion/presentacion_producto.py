from Negocio.negocio_producto import cargar_producto, crear_producto, buscar_producto
from Datos.repositorios.repositorio_producto import producto_por_id, guardar_producto
from Datos.modelos.producto import Producto
from prettytable import PrettyTable

def mostrar_producto():
    tabla_producto = PrettyTable()
    tabla_producto = cargar_producto(tabla_producto)
    print(tabla_producto)

def datos_producto():
    categoria = input('Ingrese la categoria del producto: ')
    nombre = input('Ingrese el nombre del producto: ')
    crear_producto(categoria,nombre.title())

def buscar_nombre_producto(nombre):
    tabla_producto = PrettyTable()
    tabla_producto = buscar_producto(tabla_producto,nombre)
    print(tabla_producto)

def actualizar_producto():
    nombre = input('Ingrese el nombre del producto: ')
    buscar_nombre_producto(nombre)
    id_ingresado = input('Ingrese ID del producto para modificar: ')
    producto = producto_por_id(id_ingresado)
    nombre_nuevo = input('Ingrese nombre nuevo del producto (o ENTER para conservar): ')
    categoria_nueva = input('Ingrese categoria nueva del producto (o ENTER para conservar): ')

    if nombre_nuevo != '':
        producto.nombre_producto = nombre_nuevo.title()
    if categoria_nueva != '':
        producto.categoria = categoria_nueva.title()
    respuesta = guardar_producto(producto)
    if respuesta == 1:
        print(f'Producto {producto.nombre_producto} actualizado con exito')

def eliminar_producto():
    nombre = input('Ingrese nombre del producto: ')
    buscar_nombre_producto(nombre)
    id_ingresado = input('Ingrese id del producto para eliminar: ')
    producto = producto_por_id(id_ingresado)
    producto.habilitado = False
    respuesta = guardar_producto(producto)
    if respuesta == 1:
        print(f'Tienda {producto.nombre_producto} eliminado con exito')