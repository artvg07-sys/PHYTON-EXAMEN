# EJERCICIO ADICIONAL 10 — Mostrar servicio y puerto
# Objetivo: usar items() para obtener clave y valor en la función.
def mostrar_puertos(servicios):
    for servicio, puerto in servicios.items():
        print(f"El servicio {servicio} usa el puerto {puerto}")


servicios = {"ssh": 22, "http": 80, "ftp": 21}
mostrar_puertos(servicios)
# El servicio ssh usa el puerto 22
# El servicio http usa el puerto 80
# El servicio ftp usa el puerto 21
