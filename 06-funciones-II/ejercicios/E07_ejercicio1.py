# EJERCICIO 1 — Información de un servidor
# Objetivo: función que recibe un diccionario y muestra nombre e IP.
def muestra_servidor(servidor):
    # Consultamos las claves del diccionario recibido.
    print(servidor["nombre"])
    print(servidor["ip"])


equipo = {"nombre": "SRV01", "ip": "192.168.1.10"}
muestra_servidor(equipo)  # Invocamos con el diccionario como argumento.
# Resultado: SRV01 y 192.168.1.10, cada uno en una línea.
