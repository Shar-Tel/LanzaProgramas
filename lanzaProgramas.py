import psutil  # Librería para interactuar con los procesos del sistema
import os, inspect  # Para obtener información del sistema y del propio script
import time  # Para pausas temporales
import csv  # Para leer archivos CSV
from subprocess import Popen  # Para lanzar nuevos procesos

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
                    # Verifica si el programa no está en la lista de procesos activos
                    if not p in (p.name() for p in psutil.process_iter()):
                        print(p + " apagado")  # Informa que el programa está apagado
                        # Intenta lanzar el programa usando lxterminal (comando de Linux)
                        Popen(['lxterminal -e ./'+p], cwd=directorio, shell=True)
                except:
                    pass  # Ignora cualquier error al intentar comprobar o lanzar el proceso
            time.sleep(10)  # Espera 10 segundos antes de volver a comprobar

    except KeyboardInterrupt:
        # Sale del programa si se recibe una interrupción de teclado (Ctrl+C)
        exit()

if __name__ == "__main__":
    main()  # Llama a la función principal si el script se ejecuta directamente