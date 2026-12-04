# EJERCICIO 4 — Renombrar un archivo
# Objetivo: renombrar /tmp/informe.txt como /tmp/informe.old.
# El enunciado presupone que el origen existe. Usa un archivo propio.
import os
origen = "/tmp/informe.txt"
destino = "/tmp/informe.old"
# Evitar operar sobre un origen inexistente o sobrescribir un destino.
if not os.path.isfile(origen):
    print("No existe el archivo de origen")
elif os.path.lexists(destino):
    print("El destino ya existe; no se renombra")
else:
    os.rename(origen, destino)  # src primero, dst segundo.
    print(f"Renombrado: {destino}")
# Prueba en un entorno controlado: prepara un informe.txt propio
# y comprueba que informe.old no exista antes de ejecutar.
