# EJERCICIO 1 — Conversión a entero
# Objetivo: pedir un entero y tratar entradas no convertibles.
try:
    numero = int(input("Introduce un número entero: "))
except ValueError:
    print("Debe introducir un número entero")
else:
    print("Número:", numero)
# Pruebas: 12 -> Número: 12; hola o 2.5 -> mensaje de error.
