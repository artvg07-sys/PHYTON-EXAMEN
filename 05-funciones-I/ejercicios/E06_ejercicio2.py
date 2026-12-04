# EJERCICIO 2 — Contenido de /tmp
# Objetivo: obtener una lista de entradas de /tmp y recorrerla.
import os
ruta = "/tmp"  # Ruta indicada en el enunciado (Linux).
if os.path.isdir(ruta):
    elementos = os.listdir(ruta)  # Devuelve una lista de nombres.
    for nombre in elementos:
        print(nombre)
else:
    print("No existe /tmp en este sistema")
# En Windows puede utilizarse tempfile.gettempdir() como adaptación.
# La salida varía según los archivos que existan; el orden no es fijo.
