# Reto: indicar si el servidor está activo y si CPU o RAM alcanzan 80%.
cpu = 90
ram = 65
servidor_activo = True
if servidor_activo:  # Estado del servidor.
    print("Servidor funcionando")
else:
    print("Servidor apagado")
# or: basta con que uno de los recursos alcance el límite.
if cpu >= 80 or ram >= 80:
    print("Alerta de recursos")
else:
    print("Recursos correctos")
# Prueba: CPU=90, RAM=65 -> alerta; CPU=70 y RAM=65 -> correctos.
