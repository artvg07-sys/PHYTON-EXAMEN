# EJERCICIO 4 — Comparar dos números
# Objetivo: determinar cuál es mayor o si son iguales.
a = int(input("Número A: "))
b = int(input("Número B: "))
if a > b:
    print(f"{a} es mayor")
elif b > a:
    print(f"{b} es mayor")
else:  # Si ninguno es mayor que el otro, son iguales.
    print("Son iguales")
# Pruebas: 10,5 -> 10 es mayor; 5,10 -> 10 es mayor;
# 10,10 -> Son iguales.
