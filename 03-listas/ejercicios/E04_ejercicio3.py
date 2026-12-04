# EJERCICIO 3 — Buscar una IP
# Objetivo: pedir una IP e indicar si pertenece a la lista.
ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]
ip = input("IP a buscar: ")  # IP es texto, no un número.
if ip in ips:  # Comprueba coincidencia exacta de un elemento.
    print("IP encontrada")
else:
    print("IP no encontrada")
# Pruebas: 10.0.0.1 -> encontrada; 8.8.8.8 -> no encontrada.
