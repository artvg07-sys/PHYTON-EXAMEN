# RETO ASIR — Guardar CPU de varios servidores y calcular estadísticas.
cantidad = int(input("Cantidad de servidores: "))
cpu = []  # Lista vacía: almacenará porcentajes.
if cantidad <= 0:
    print("Cantidad incorrecta")
else:
    for i in range(1, cantidad + 1):
        valor = float(input(f"CPU de SRV{i} (%): "))
        while valor < 0 or valor > 100:
            valor = float(input("CPU entre 0 y 100: "))
        cpu.append(valor)  # Guardar cada valor válido.
    alertas = 0
    suma = 0
    for valor in cpu:
        suma += valor
        if valor >= 80:
            alertas += 1
    print("Valores registrados:", cpu)
    print("Alertas:", alertas)
    print(f"Media: {suma / len(cpu):.2f}%")
    print("Mínimo:", min(cpu))
    print("Máximo:", max(cpu))
# Prueba: 3, 45, 85, 95 -> 2 alertas, 75.00%, mínimo 45 y máximo 95.
# Simulación: no lee el hardware real.
