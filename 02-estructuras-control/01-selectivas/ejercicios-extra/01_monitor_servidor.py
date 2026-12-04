# RETO ASIR — Monitor de CPU y RAM
# Objetivo: crítico si cualquiera >=90, alerta si cualquiera >=80,
# normal si ambos <80. Comprobar primero el caso más grave.
servidor = input("Servidor: ")
cpu = float(input("CPU (%): "))
ram = float(input("RAM (%): "))
print(f"Servidor: {servidor}")
if cpu < 0 or cpu > 100 or ram < 0 or ram > 100:
    print("Porcentajes incorrectos")
elif cpu >= 90 or ram >= 90:
    print("Estado crítico")
elif cpu >= 80 or ram >= 80:
    print("Estado de alerta")
else:
    print("Estado normal")
# Pruebas: 95,30 -> crítico; 70,80 -> alerta; 79,79 -> normal.
# Los datos son simulados, no se consulta el hardware real.
