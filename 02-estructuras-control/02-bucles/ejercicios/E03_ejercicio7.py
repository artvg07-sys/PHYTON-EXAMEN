# EJERCICIO 7 — Posiciones y caracteres
# Objetivo: mostrar el índice de cada carácter junto con su valor.
palabra = input("Palabra: ")
# len cuenta caracteres; range genera los índices válidos desde cero.
for i in range(len(palabra)):
    print(f"{i}: {palabra[i]}")  # Accedemos al carácter en la posición i.
# Prueba: sol -> 0: s, 1: o, 2: l (uno por línea).
