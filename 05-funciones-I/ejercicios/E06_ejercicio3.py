# EJERCICIO 3 — Crear directorio dentro de /tmp
# Objetivo: pedir un nombre y crear una carpeta dentro de /tmp.
import os
nombre = input("Nombre del directorio: ").strip()
# Aceptar un nombre sencillo, no rutas absolutas ni subdirectorios.
if not nombre or nombre in (".", "..") or "/" in nombre or "\\" in nombre:
    print("Nombre incorrecto: introduce solo el nombre de la carpeta")
elif not os.path.isdir("/tmp"):
    print("No existe /tmp en este sistema")
else:
    ruta = os.path.join("/tmp", nombre)
    if os.path.exists(ruta):
        print("Ya existe una entrada con ese nombre")
    else:
        os.mkdir(ruta)  # Crea la carpeta real; requiere permisos.
        print(f"Directorio creado: {ruta}")
# Prueba: python_practica_06 -> /tmp/python_practica_06 si no existe.
# No usar sudo. Si faltan permisos, mkdir puede lanzar una excepción.
