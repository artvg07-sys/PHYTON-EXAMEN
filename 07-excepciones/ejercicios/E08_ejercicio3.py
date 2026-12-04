# EJERCICIO 3 — Crear un directorio
# Objetivo: os.mkdir con control de permisos y existencia.
# Usa una ruta propia de prácticas: crea una carpeta real.
import os

ruta = input("Nombre del directorio: ")
try:
    os.mkdir(ruta)
except FileExistsError:
    print("El directorio ya existe")
except PermissionError:
    print("No tiene permisos")
except FileNotFoundError:
    print("Algún directorio intermedio no existe")
else:
    print("Directorio creado")
# Prueba: carpeta nueva, después repetir el mismo nombre.
# FileNotFoundError es una ampliación del mínimo exigido.
