# Reto: calcular espacio libre y ocupación; alerta a partir del 80%.
servidor = input("Servidor: ")
total = float(input("Capacidad total (GB): "))
ocupado = float(input("Espacio ocupado (GB): "))
# Validar límites evita división por cero y datos incoherentes.
if total <= 0 or ocupado < 0 or ocupado > total:
    print("Datos incorrectos")
else:
    libre = total - ocupado
    porcentaje = ocupado / total * 100
    print(f"Servidor: {servidor}")
    print(f"Espacio libre: {libre:.2f} GB")
    print(f"Ocupación: {porcentaje:.2f}%")
    if porcentaje >= 80:
        print("ALERTA: almacenamiento")
    else:
        print("Almacenamiento correcto")
# Prueba: SRV01, 500, 400 -> 100 GB libres y 80%, alerta.
