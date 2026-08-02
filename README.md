LanzaProgramas
================

Descripción
-----------
Programa para asegurarse de que una lista de aplicaciones siempre esté en ejecución. Comprueba periódicamente si los procesos están activos y, si alguno no lo está, lo inicia.

Características
---------------
- Lee la lista de programas desde un archivo (programas.txt).
- Comprueba y relanza procesos que no estén en ejecución.
- Diseñado para entornos Linux.

Requisitos
----------
- Python 3.x (si la implementación es en Python) o el intérprete correspondiente según el script.
- Permisos para ejecutar los programas listados.

Instalación
-----------
1. Clona o copia el repositorio a tu máquina.
2. Coloca los comandos a ejecutar en el archivo programas.txt, separados por comas o una entrada por línea según la implementación.

Formato de programas.txt
------------------------
Ejemplo:


	/usr/bin/programa1, /usr/bin/programa2

Uso
---
Ejecuta el script principal. Dependiendo de la implementación puede ser algo como:

	python3 lanza_programas.py

El script se encargará de leer programas.txt, comprobar el estado de los procesos y relanzar los que falten cada cierto intervalo.

Consideraciones
--------------
- Asegúrate de que las rutas y permisos de los ejecutables son correctos.
- Para ejecución continua y autoarranque, considera crear un servicio systemd que ejecute este script.



Licencia
--------
Incluye aquí la licencia que corresponda (por ejemplo MIT).

