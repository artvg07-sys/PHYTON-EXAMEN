# EJERCICIO 1 — Directorio actual
# Objetivo: utilizar os para mostrar la ruta de trabajo actual.
import os
# getcwd no necesita argumentos y devuelve un str.
directorio = os.getcwd()
print(f"Directorio actual: {directorio}")
# La ruta depende de desde dónde se ejecute el programa.
