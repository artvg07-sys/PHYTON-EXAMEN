# RETO ASIR — Monitor de varios servidores
# Objetivo: pedir cuántos servidores se revisan; leer CPU de cada uno,
# avisar si CPU >=80%, contar alertas y calcular la media.
cantidad = int(input("Cantidad de servidores: "))
if cantidad <= 0:
    print("Debe haber al menos un servidor")
else:
    alertas = 0  # Contador de servidores en alerta.
    suma_cpu = 0  # Acumulador de porcentajes.
    for i in range(1, cantidad + 1):
        cpu = float(input(f"CPU del servidor {i} (%): "))
        # Volver a pedir hasta obtener un porcentaje dentro de los límites.
        while cpu < 0 or cpu > 100:
            cpu = float(input("Introduce un porcentaje entre 0 y 100: "))
        suma_cpu += cpu  # Acumular todas las CPU válidas.
        if cpu >= 80:
            print("ALERTA")
            alertas += 1  # Contar solo los servidores en alerta.
        else:
            print("Normal")
    # Fuera del bucle: calcular e imprimir el resumen final.
    media = suma_cpu / cantidad
    print(f"Servidores revisados: {cantidad}")
    print(f"En alerta: {alertas}")
    print(f"CPU media: {media:.2f}%")
# Prueba: 3 servidores, CPU 45,85,95 -> 2 alertas y media 75.00%.
# Las cifras se introducen a mano, no son mediciones reales.
