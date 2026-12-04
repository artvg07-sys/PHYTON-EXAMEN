# Ejemplos básicos y métodos del tema, sin entrada interactiva.
servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
print(servidor["nombre"])
print(servidor.get("ram", "No disponible"))
servidor["puerto"] = 443
servidor.update({"ip": "192.168.1.20", "activo": True})
claves = servidor.keys()  # Vista dinámica.
servidor["cpu"] = 85
print(claves)  # Incluye cpu aunque se añadió después.
for clave, valor in servidor.items():
    print(f"{clave} => {valor}")
print("cpu" in servidor)  # True.
print(443 in servidor.values())  # True.
print(servidor.pop("cpu"))  # 85; elimina la entrada.
print(len(servidor))
