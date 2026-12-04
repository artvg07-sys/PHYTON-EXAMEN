# EJERCICIO 5 — Repetir hasta cero CON break
# Objetivo: resolver el ejercicio anterior usando while True.
while True:
    numero = int(input("Número (0 para salir): "))
    if numero == 0:
        break  # Sale antes de mostrar el cero.
    print(f"Has introducido: {numero}")
print("Fin del programa")
# Prueba: 5,8,0 -> muestra 5,8 y Fin del programa.
