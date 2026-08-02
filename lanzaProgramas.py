
"""
Script: lanzaProgramas.py
Descripción: Este programa lee una lista de nombres de programas desde 'programas.txt'
y comprueba continuamente si cada uno está en ejecución. Si algún programa no se
encuentra entre los procesos activos, intenta lanzarlo desde el directorio del
script usando lxterminal. Muestra mensajes de estado y captura errores.

Autor: Ximo León
"""

import csv  # Para leer archivos CSV
import inspect
import os  # Para obtener información del sistema y del propio script
import sys  # Para interactuar con el sistema y manejar la salida del programa  
import time  # Para pausas temporales
from subprocess import Popen  # Para lanzar nuevos procesos

import psutil  # Librería para interactuar con los procesos del sistema

programas = []
# Lee el archivo 'programas.txt' y almacena los nombres de los programas en la lista 'programas'
with open('programas.txt') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',')
    for row in csv_reader:
        programas = row  # Se asume que solo hay una fila con los nombres de los programas

def main():
    try:
        # Obtiene el directorio donde está el script actual
        directorio = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
        while True:  # Bucle infinito
            for p in programas:  # Recorre cada programa de la lista
                try:
                    p=p.strip()  # Elimina espacios en blanco al inicio y al final del nombre del programa
                    # Verifica si el programa no está en la lista de procesos activos
                    if not p in (p.name() for p in psutil.process_iter()):
                        print(p + " apagado")  # Informa que el programa está apagado
                        # Intenta lanzar el programa usando lxterminal (comando de Linux)
                        Popen([f'lxterminal -e ./{p}'], cwd=directorio, shell=True)
                except Exception as e:  # noqa: BLE001
                    print(f"Error al intentar lanzar {p}: {e}")  # Muestra cualquier error que ocurra al intentar lanzar el programa
                time.sleep(10)  # Espera 10 segundos antes de volver a comprobar

    except KeyboardInterrupt:
        # Sale del programa si se recibe una interrupción de teclado (Ctrl+C)
        sys.exit()

if __name__ == "__main__":
    main()  # Llama a la función principal si el script se ejecuta directamente