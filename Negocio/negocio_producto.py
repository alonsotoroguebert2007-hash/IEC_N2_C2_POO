from Datos.repositorios.repositorio_producto import listado_productos, guardar_producto, producto_por_nombre
from prettytable import PrettyTable
from Datos.modelos.producto import Producto


def cargar_producto(tabla: PrettyTable):
    productos = listado_productos()
    tabla.field_names = ['id', 'nombre', 'categoría', 'descripcion','precio']

    if productos:
        for producto in productos:
            tabla.add_row([producto.id_producto, producto.nombre, producto.categoria, producto.descripcion, producto.precio])

    return tabla  

def buscar_producto(tabla: PrettyTable,nombre):
    productos = producto_por_nombre(nombre)
    tabla.field_names = ['id', 'nombre', 'categoría', 'descripcion', 'precio']

    if productos:
            for producto in productos:
                tabla.add_row([producto.id_producto, producto.nombre, producto.categoria, producto.descripcion, producto.precio])
    
    return tabla  

def crear_producto(categoria, nombre):
     nuevo_producto = Producto()
     nuevo_producto.categoria = categoria
     nuevo_producto.nombre = nombre
     producto = guardar_producto(nuevo_producto)
     if producto == 1:
          print(f'Se ha guardado el producto {nuevo_producto.nombre} con ID {nuevo_producto.id_producto}')
                                                              