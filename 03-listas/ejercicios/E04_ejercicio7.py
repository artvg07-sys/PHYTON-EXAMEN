# EJERCICIO 7 — Calcular media de notas
# Objetivo: leer notas separadas por ;, convertir a float y calcular media.
lectura = input("Notas separadas por ;: ")
notas = lectura.split(";")  # Lista de cadenas, todavía no de números.
suma = 0  # Acumulador fuera del bucle.
for nota in notas:
    suma += float(nota)  # Convertir cada dato antes de sumarlo.
media = suma / len(notas)  # Dividir por la cantidad de notas.
print(f"Media: {media:.2f}")
# Prueba: 5;7.5;8;6 -> 6.62 (6.625 antes de formatear).
# Se supone entrada válida: al menos una nota, sin separadores vacíos.
