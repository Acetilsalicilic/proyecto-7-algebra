# Instrucciones para trabajar en el proyecto

## Instalación del ambiente
Requisitos para desarrollar:
- Python (3.13 en adelante de preferencia)
- matplotlib
- pytest

Para poder comenzar a trabajar, se deben seguir los sigueintes pasos:
1. Instalar python (En windows, está disponible gratis en la tienda de microsoft).
2. Comprobar la instalación usando `$ python --version`, debería salir un número de versión.
3. Instalar los paquetes: `$ pip install matplotlib pytest`.

Una vez hecho eso, debería estar listo para trabajar. Ahora, sólo es descargar el código.

## Arqutiectura
La arquitectura del proyecto es algo así:

![alt text](arquitectura.png)

Tenemos tres elementos principales:
1. Backend de cálculo
2. Backend de gráficos
3. Frontends (interfaces de usuario)