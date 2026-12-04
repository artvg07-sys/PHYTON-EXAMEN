# EJERCICIO 2 — Positivo, negativo o cero
# Objetivo: clasificar un número entero en tres categorías.
numero = int(input("Número: "))
# Comprobamos primero si está por encima de cero.
if numero > 0:
    print("Positivo")
elif numero < 0:  # Solo si no fue positivo.
    print("Negativo")
else:  # Si no es mayor ni menor, es cero.
    print("Cero")
# Pruebas: 15 -> Positivo; -8 -> Negativo; 0 -> Cero.
