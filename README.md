# Restaurante Gourmet

Aplicación web desarrollada con Flask para gestionar los cocineros de un restaurante.

## Tecnologías utilizadas

- Python
- Flask
- HTML
- CSS
- Jinja
- JSON


## Instalación

Primero instalar Flask:

pip install flask


## Ejecutar aplicación

Desde la carpeta del proyecto:

py app.py


Después abrir el navegador:

http://127.0.0.1:5000



## Funcionalidades

La aplicación permite:

- Mostrar todos los cocineros mediante una petición GET.
- Añadir nuevos cocineros mediante una petición POST.
- Guardar la información en un archivo JSON.
- Usar plantillas HTML con Jinja.


## Organización del proyecto

app.py:
Archivo principal con las rutas y lógica de Flask.

templates:
Contiene las páginas HTML.

static:
Contiene los estilos CSS.

cocineros.json:
Archivo donde se almacenan los datos.