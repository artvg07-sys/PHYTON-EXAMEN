# EJERCICIO 4 — Buscar una clave
# Objetivo: solicitar una clave y mostrar su valor si existe.
equipo = {"hostname": "server01", "ip": "192.168.1.10", "so": "Linux"}
clave = input("Clave a buscar: ")
# in comprueba las claves, no los valores.
if clave in equipo:
    print(f"{clave}: {equipo[clave]}")  # Usamos la variable sin comillas.
else:
    print("La clave no existe")
# Pruebas: so -> so: Linux; ram -> La clave no existe.
