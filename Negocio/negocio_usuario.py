from Datos.repositorios.respositorio_usuario import listado_usuarios_habilitados,guardar_usuario, usuario_por_rut
from prettytable import PrettyTable
from Datos.modelos.usuario import Usuario
from datetime import datetime

def cargar_usuarios(tabla: PrettyTable):
    usuarios = listado_usuarios_habilitados()
    tabla.field_names = ['Id','RUT','Nombre Completo','Correo','Contacto','Fecha Nacimiento','Género']

    if usuarios:
        for usuario in usuarios:
            nombre_completo = f'{usuario.nombre}'
            genero_usuario = ''
            match usuario.genero:
                case 184:
                    genero_usuario = 'Masculino'
                case 185:
                    genero_usuario = 'Femenino'
                case 186:
                    genero_usuario = 'Otro'
    
            tabla.add_row([
                usuario.id_usuario, 
                usuario.rut, 
                nombre_completo, 
                usuario.correo, 
                usuario.telefono,
                usuario.fecha_nac,
                genero_usuario,
                ])

    return tabla

def buscar_usuario_rut(rut):
    if rut:
        usuario = usuario_por_rut(rut)
        if not usuario:
            mensaje = 'Usuario NO encontrado...'
        else:
            mensaje = 'Usuario encontrado!'
            
    return usuario, mensaje

def crear_usuario(str_rut, str_nombre, str_fecha_nac, str_correo, telefono, genero, str_contrasenia):
    nuevo_usuario = Usuario()
    nuevo_usuario.rut = str_rut
    nuevo_usuario.nombre = str_nombre
    nuevo_usuario.fecha_nac = str_fecha_nac
    nuevo_usuario.correo = str_correo
    nuevo_usuario.telefono = telefono
    
    if str_fecha_nac == '':
        nuevo_usuario.fecha_nac = None
    else:        
        nuevo_usuario.fecha_nac = datetime.strptime(str_fecha_nac, "%d/%m/%Y")
    
    match genero:
        case '1':
            genero = 184
        case '2':
            genero = 185
        case '3':
            genero = 186

    nuevo_usuario.genero = genero
    nuevo_usuario.habilitado = True
    nuevo_usuario.contrasena = str_contrasenia
    usuario = guardar_usuario(nuevo_usuario)
    if usuario == 1:
        print(f'Usuario gurdado con éxito {nuevo_usuario.nombre} con ID: {nuevo_usuario.id_usuario}')
        
def modificar_usuario(str_rut, str_nombre, str_correo, telefono, str_fecha_nac, genero, usuario:Usuario):
    if str_rut != '' and str_rut != usuario.rut:
        usuario.rut = str_rut
    
    if str_nombre != '' and str_nombre != usuario.nombre:
        usuario.nombre = str_nombre
        
    
    if str_correo != '' and str_correo != usuario.correo:
        usuario.correo = str_correo
    
    if telefono != 0 and telefono != usuario.telefono:
        usuario.telefono = telefono
    
    if str_fecha_nac != '' and str_fecha_nac != usuario.fecha_nac:
        usuario.fecha_nac = datetime.strptime(str_fecha_nac, "%d/%m/%Y")
    
    if genero != '' and genero != usuario.genero:
        match genero:
            case '1':
                usuario.genero = 184
            case '2':
                usuario.genero = 185
            case '3':
                usuario.genero = 186

    usuario = guardar_usuario(usuario)
    if usuario == 1:
        print(f'Usuario gurdado con éxito {usuario.nombre} con ID: {usuario.id_usuario}')