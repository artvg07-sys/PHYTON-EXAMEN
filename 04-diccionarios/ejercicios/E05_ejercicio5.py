# EJERCICIO 5 — Recorrer clave y valor
# Objetivo: mostrar cada servicio con su puerto.
puertos = {"ssh": 22, "http": 80, "https": 443}
# items devuelve pares; cada vuelta obtiene una clave y su valor.
for servicio, puerto in puertos.items():
    print(f"{servicio} => {puerto}")
# Resultado:
# ssh => 22
# http => 80
# https => 443
