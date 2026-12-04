# EJERCICIO 5 — Diccionario de servidor
# Objetivo: consultar una clave usando corchetes y controlar KeyError.
servidor = {"nombre": "web01", "ip": "192.168.1.20", "puerto": 80}
clave = input("Clave: ")
try:
    valor = servidor[clave]
except KeyError:
    print("La clave no existe")
else:
    print(valor)
# Pruebas: puerto -> 80; ram -> La clave no existe.
