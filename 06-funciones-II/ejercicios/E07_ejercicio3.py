# EJERCICIO 3 — Validar un puerto
# Objetivo: devolver True si un entero está entre 1 y 65535, inclusive.
def puerto_valido(puerto):
    return 1 <= puerto <= 65535  # Comparación devuelve bool.


puerto = int(input("Puerto: "))
print(puerto_valido(puerto))
# Pruebas: 1 -> True; 443 -> True; 65535 -> True; 0 y 65536 -> False.
