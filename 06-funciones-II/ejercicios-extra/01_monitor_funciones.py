# RETO ASIR — Monitor de servidores dividido en funciones.
# Lectura manual de porcentajes, no monitorización real.
def leer_cpu():
    cpu = float(input("CPU (%): "))
    while cpu < 0 or cpu > 100:
        cpu = float(input("CPU entre 0 y 100: "))
    return cpu


def estado_cpu(cpu):
    if cpu >= 90:
        return "Crítico"
    elif cpu >= 80:
        return "Alerta"
    return "Normal"


def mostrar_informe(servidores):
    alertas = 0
    suma = 0
    for nombre, cpu in servidores.items():
        estado = estado_cpu(cpu)  # Reutilizar la clasificación.
        print(f"{nombre}: {cpu:.2f}% - {estado}")
        suma += cpu
        if cpu >= 80:
            alertas += 1
    if servidores:
        print(f"Media: {suma / len(servidores):.2f}%")
    print("Alertas:", alertas)


servidores = {}
cantidad = int(input("Cantidad de servidores: "))
for i in range(cantidad):
    nombre = input(f"Nombre {i + 1}: ").strip()
    while not nombre or nombre in servidores:
        nombre = input("Introduce un nombre nuevo: ").strip()
    servidores[nombre] = leer_cpu()
mostrar_informe(servidores)
# Prueba: 3 servidores con CPU 45,85,95 -> media 75%, 2 alertas.
# Se supone entrada numérica válida.
