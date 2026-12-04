# Ejemplos de estructuras selectivas independientes.
cpu = 95
if cpu >= 90:  # Umbral más alto primero.
    print("Crítico")
elif cpu >= 80:
    print("Alerta")
elif cpu >= 50:
    print("Moderado")
else:
    print("Normal")
activo = True
temperatura = 85
if activo:  # La temperatura solo se revisa si está encendido.
    if temperatura >= 80:
        print("Alerta de temperatura")
    else:
        print("Temperatura correcta")
else:
    print("Apagado")
# Dos if independientes: las dos condiciones pueden ser ciertas.
if cpu > 50:
    print("Mayor que 50")
if cpu > 90:
    print("Mayor que 90")
