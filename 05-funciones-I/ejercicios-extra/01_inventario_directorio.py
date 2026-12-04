# RETO ASIR — Inventario de un directorio (solo lectura).
# Objetivo: pedir ruta, listar entradas, distinguir archivos y carpetas
# y mostrar un resumen. No modifica ni elimina datos.
import os
ruta = input("Directorio a inspeccionar (Enter para actual): ").strip()
if not ruta:
    ruta = os.getcwd()
if not os.path.isdir(ruta):
    print("La ruta no es un directorio")
else:
    archivos = 0
    carpetas = 0
    otros = 0
    elementos = os.listdir(ruta)
    for nombre in elementos:
        ruta_completa = os.path.join(ruta, nombre)
        # Comprobar enlaces primero para no contarlos como su destino.
        if os.path.islink(ruta_completa):
            otros += 1
            print(f"[ENLACE] {nombre}")
        elif os.path.isfile(ruta_completa):
            archivos += 1
            print(f"[ARCHIVO] {nombre}")
        elif os.path.isdir(ruta_completa):
            carpetas += 1
            print(f"[CARPETA] {nombre}")
        else:
            otros += 1
            print(f"[OTRO] {nombre}")
    print(f"Archivos: {archivos}")
    print(f"Carpetas: {carpetas}")
    print(f"Otros: {otros}")
    print(f"Total: {len(elementos)}")
# Se supone que tenemos permisos de lectura. No recorre subdirectorios.
# La salida depende del contenido real de la ruta.
