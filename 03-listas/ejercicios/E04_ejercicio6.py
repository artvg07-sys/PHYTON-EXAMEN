# EJERCICIO 6 — Usuarios separados por comas
# Objetivo: leer nombres, convertir a lista y mostrar uno por línea.
texto = input("Usuarios separados por comas: ")
usuarios = texto.split(",")  # Divide por cada coma.
for usuario in usuarios:  # Recorre directamente los nombres.
    print(usuario.strip())  # Quita espacios externos, si los hay.
# Prueba: ana,luis,marta -> ana, luis y marta en líneas separadas.
