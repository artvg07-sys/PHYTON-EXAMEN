# EJERCICIO 8 — Comprensión de listas
# Objetivo: transformar una lista de cadenas en una de enteros.
numeros = ["10", "20", "30", "40"]
# Para cada x, aplicar int(x) y añadir el resultado a una nueva lista.
enteros = [int(x) for x in numeros]
print(enteros)
print(type(enteros[0]))  # Verificar que ahora es int.
# Resultado: [10, 20, 30, 40] y <class 'int'>.
# Alternativa equivalente sin comprensión:
# enteros = []
# for x in numeros:
#     enteros.append(int(x))
