# EJERCICIO 4 — Posición de una IP
# Objetivo: ampliar ejercicio 3, mostrando la posición sin ValueError.
ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]
ip = input("IP a buscar: ")
if ip in ips:  # Primero comprobar que existe.
    posicion = ips.index(ip)  # Primera coincidencia, desde cero.
    print(f"IP encontrada en la posición {posicion}")
else:
    print("IP no encontrada")
# Pruebas: 10.0.0.1 -> posición 1; 8.8.8.8 -> no encontrada.
