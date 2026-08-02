
"""
Script: lanzaProgramas.py
Descripción: Este programa lee una lista de nombres de programas desde 'programas.txt'
y comprueba continuamente si cada uno está en ejecución. Si algún programa no se
encuentra entre los procesos activos, intenta lanzarlo desde el directorio del
script usando lxterminal. Muestra mensajes de estado y captura errores.

Autor: Ximo León
"""

import csv
import inspect
import os
import sys
import time
from subprocess import Popen

import psutil

# Lista para almacenar los nombres de los programas a monitorizar
programas_lista = []

# Carga los programas desde el archivo CSV 'programas.txt'
# Se espera que contenga nombres de programas separados por comas
with open('programas.txt') as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',')
    for row in csv_reader:
        # Cada fila contiene la lista de programas a supervisar
        programas_lista = row
    print(f"Programas a monitorizar: {programas_lista}")

def main():
    """
    Función principal que monitoriza continuamente si los programas están ejecutándose.
    Si alguno se ha detenido, lo relanza automáticamente.
    """
    try:
        # Obtiene el directorio donde está el script actual para lanzar los programas desde ahí
        script_dir = os.path.dirname(
            os.path.abspath(inspect.getfile(inspect.currentframe()))
        )
        
        # Bucle infinito que verifica continuamente el estado de los programas
        while True:
            # Itera sobre cada programa de la lista
            for programa in programas_lista:
                try:
                    # Elimina espacios en blanco del nombre del programa
                    programa = programa.strip()

                    # Verifica si el programa no está en la lista de procesos activos
                    if not programa in (proc.name() for proc in psutil.process_iter()):
                        print(f"{programa} apagado")

                        # Lanza el programa usando lxterminal en el directorio del script
                        Popen(
                            [f'lxterminal -e ./{programa}'],
                            cwd=script_dir,
                            shell=True
                        )
                except Exception as e:  # noqa: BLE001
                    # Captura y muestra cualquier error durante el lanzamiento del programa
                    print(f"Error al intentar lanzar {programa}: {e}")
                
                # Espera 10 segundos antes de la siguiente verificación
                time.sleep(10)

    except KeyboardInterrupt:
        # Permite salir del programa presionando Ctrl+C
        sys.exit()


if __name__ == "__main__":
    main()