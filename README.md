# App Tienda --- Proyecto POO

Proyecto académico desarrollado en Python para aplicar los principios de
la **Programación Orientada a Objetos (POO)** mediante la construcción
de una aplicación de gestión para una tienda.

La aplicación organiza sus componentes por capas y contempla
funcionalidades de autenticación y administración de información
relacionada con productos, tiendas y pagos. El proyecto utiliza MySQL
como sistema de gestión de base de datos y Peewee como ORM.

## Objetivos

-   Aplicar los fundamentos de la Programación Orientada a Objetos.
-   Separar la lógica de presentación, negocio y acceso a datos.
-   Conectar una aplicación Python con una base de datos MySQL.
-   Implementar operaciones CRUD (crear, consultar, actualizar y
    eliminar).
-   Organizar el código en módulos reutilizables.

## Tecnologías

-   **Python** --- lenguaje principal.
-   **MySQL** --- sistema de gestión de base de datos.
-   **Peewee** --- ORM para interactuar con la base de datos.
-   **Git y GitHub** --- control de versiones y alojamiento del
    proyecto.

## Estructura del proyecto

El repositorio está organizado en los siguientes directorios:

``` text
IEC_N2_C2_POO/
├── Datos/          # Acceso a datos y modelos
├── Negocio/        # Lógica y reglas del negocio
├── Presentacion/   # Menús e interacción con el usuario
├── auxiliares/     # Funciones y recursos de apoyo
├── main.py         # Punto de entrada de la aplicación
├── .env            # Configuración del entorno
└── .gitignore      # Archivos excluidos del control de versiones
```

## Funcionalidades

Según la organización actual del proyecto, la aplicación contempla:

-   Inicio de sesión de usuarios.
-   Menú de administración de productos.
-   Menú de administración de tiendas.
-   Menú de gestión de pagos.
-   Operaciones CRUD para las entidades implementadas.

> Las opciones disponibles pueden variar según el avance de la
> implementación.

## Requisitos

Antes de ejecutar el proyecto, asegúrate de contar con:

-   Python instalado.
-   Un servidor MySQL en funcionamiento.
-   Una base de datos configurada para la aplicación.
-   Las dependencias de Python utilizadas por el proyecto, incluyendo
    Peewee.

## Instalación y ejecución

1.  Clona el repositorio:

    ``` bash
    git clone https://github.com/alonsotoroguebert2007-hash/IEC_N2_C2_POO.git
    ```

2.  Ingresa al directorio:

    ``` bash
    cd IEC_N2_C2_POO
    ```

3.  Crea y activa un entorno virtual (recomendado):

    ``` bash
    python -m venv venv
    ```

    En Windows:

    ``` bash
    venv\Scripts\activate
    ```

    En Linux:

    ``` bash
    source venv/bin/activate
    ```

4.  Instala las dependencias necesarias. Si el proyecto incorpora un
    archivo `requirements.txt`, puedes instalarlas con:

    ``` bash
    pip install -r requirements.txt
    ```

5.  Configura la conexión a MySQL mediante las variables de entorno que
    utiliza el proyecto. Comprueba que el servidor esté iniciado y que
    la base de datos exista.

6.  Ejecuta la aplicación desde el directorio raíz:

    ``` bash
    python main.py
    ```

## Arquitectura

El proyecto utiliza una separación por responsabilidades:

-   **Datos:** contiene los componentes relacionados con los modelos y
    el acceso a la base de datos.
-   **Negocio:** concentra la lógica de la aplicación y las operaciones
    que se realizan sobre los datos.
-   **Presentación:** gestiona la interacción con el usuario mediante
    los menús y las opciones de la aplicación.
-   **Auxiliares:** reúne utilidades de apoyo utilizadas por otros
    módulos.

Esta organización busca facilitar el mantenimiento, la lectura y la
ampliación del código.

## Base de datos

La aplicación utiliza MySQL. La estructura de la base de datos debe
corresponder con los modelos definidos en el proyecto.

Antes de ejecutar la aplicación, revisa la configuración de conexión y
asegúrate de que las tablas requeridas estén creadas.

## Seguridad

-   No publiques contraseñas, credenciales ni datos sensibles en el
    repositorio.
-   Mantén las variables de entorno fuera del control de versiones.
-   Si el archivo `.env` contiene credenciales reales y ya fue
    publicado, cambia esas credenciales y deja de versionar el archivo.
-   Comparte un archivo `.env.example` con nombres de variables y
    valores de ejemplo, sin secretos.

## Estado del proyecto

Proyecto académico en desarrollo. La estructura y las funcionalidades
pueden cambiar a medida que se incorporen nuevas características.

## Autoría

Desarrollado como proyecto de Programación Orientada a Objetos.
