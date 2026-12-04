# EJERCICIO ADICIONAL 7 — Comprobar IP bloqueada
# Objetivo: pedir una IP y comprobar si aparece en la lista.
# El temario muestra "8,8,8,8"; corregimos a "8.8.8.8" por notación IPv4.
bloqueados = ["10.10.10.100", "192.168.1.200", "8.8.8.8"]


def ip_permitida(ip, lista_bloqueados):
    return ip not in lista_bloqueados


ip = input("IP: ")
if ip_permitida(ip, bloqueados):
    print("No aparece en la lista de bloqueados")
else:
    print("IP bloqueada")
# Pruebas: 8.8.8.8 -> bloqueada; 192.168.1.10 -> no aparece.
# Solo comprueba pertenencia; no valida formato ni modifica el firewall.
