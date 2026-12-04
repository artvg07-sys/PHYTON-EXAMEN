# EJERCICIO ADICIONAL 9 — Mostrar nombres de servicios
# Objetivo: función que recorre las claves del diccionario.
def mostrar_servicios(servicios):
    for servicio in servicios:
        print(servicio)


servicios = {"ssh": 22, "http": 80, "ftp": 21}
mostrar_servicios(servicios)
# Resultado: ssh, http, ftp en líneas separadas.
