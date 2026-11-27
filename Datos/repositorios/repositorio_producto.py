from Datos.conexion import base_datos
from Datos.modelos.producto import Producto
from auxiliares.auxiliar import mensaje_error_orm

database = base_datos

def listado_productos_habilitados():
    producto = Producto.select().where(Producto.habilitado == True)
    return producto

def listado_productos_deshabilitadas():
    producto = Producto.select().where(Producto.habilitado == False)
    return producto

def listado_productos():
    producto = Producto.select()
    return producto

def guardar_producto(producto: Producto):
    try:
        producto_nuevo = producto.save()
        return producto_nuevo
    except Exception as error:
        print(f'{mensaje_error_orm} {error}')

def producto_por_nombre(producto_nombre):
    try:
     producto = Producto.select().where(Producto.nombre.contains(producto_nombre), Producto.habilitado == True)
     if producto:
         return producto
    except Exception as error:
        print(f'Ha ocurrido un error {error}')

def producto_por_id(id):
    try:
        producto = Producto[id]
        if producto:
            return producto
    except Exception as error:
        print(f'Ha ocurrido un error {error}')