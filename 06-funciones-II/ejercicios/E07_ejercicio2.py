# EJERCICIO 2 — Estado del servidor
# El título oficial dice "Parámetro opcional", pero el enunciado pide
# añadir la clave booleana activo y mostrar Up o Down según su valor.
def muestra_servidor(servidor):
    print(servidor["nombre"])
    print(servidor["ip"])
    if servidor["activo"]:
        print("Up")
    else:
        print("Down")


equipo = {"nombre": "SRV01", "ip": "192.168.1.10", "activo": True}
muestra_servidor(equipo)
equipo["activo"] = False
muestra_servidor(equipo)
# Prueba: True -> Up; False -> Down.
# Si activo fuera opcional, se podría usar servidor.get("activo", False).
