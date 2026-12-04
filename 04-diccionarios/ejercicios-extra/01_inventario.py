# RETO ASIR — Inventario de servidores con diccionarios anidados.
# Guardar nombre, IP y CPU, listar y contar alertas.
# Los valores se introducen a mano; no es monitorización real.
servidores = {}
cantidad = int(input("Cantidad de servidores: "))
if cantidad <= 0:
    print("Cantidad incorrecta")
else:
    for i in range(cantidad):
        nombre = input(f"Nombre del servidor {i + 1}: ").strip()
        # Evitar nombres vacíos y entradas duplicadas.
        while not nombre or nombre in servidores:
            nombre = input("Introduce un nombre nuevo: ").strip()
        ip = input("IP: ")
        cpu = float(input("CPU (%): "))
        while cpu < 0 or cpu > 100:
            cpu = float(input("CPU entre 0 y 100: "))
        servidores[nombre] = {"ip": ip, "cpu": cpu}
    alertas = 0
    for nombre, datos in servidores.items():
        print(f"{nombre} - IP: {datos['ip']} - CPU: {datos['cpu']}%")
        if datos["cpu"] >= 80:
            print("ALERTA")
            alertas += 1
    print("Total de alertas:", alertas)
# Prueba: SRV01,192.168.1.10,45; SRV02,192.168.1.20,85 -> 1 alerta.
# Se suponen entradas numéricas válidas. No se valida el formato de IP.
