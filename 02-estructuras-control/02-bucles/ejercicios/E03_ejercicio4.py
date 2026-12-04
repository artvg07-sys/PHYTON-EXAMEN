# EJERCICIO 4 — Repetir hasta cero SIN break
# Objetivo: pedir números y mostrarlos mientras sean distintos de cero.
# Primero leemos un dato para poder evaluar la condición del while.
numero = int(input("Número (0 para salir): "))
while numero != 0:
    print(f"Has introducido: {numero}")
    # Renovar el valor permite que la condición cambie.
    numero = int(input("Otro número: "))
# El cero no se muestra como dato, porque la condición se hace falsa.
print("Fin del programa")
# Prueba: 5,8,0 -> muestra 5,8 y Fin del programa.
