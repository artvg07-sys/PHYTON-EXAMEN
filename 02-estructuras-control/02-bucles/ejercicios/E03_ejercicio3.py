# EJERCICIO 3 — Suma del 1 a un número
# Objetivo: pedir un entero positivo y acumular todos los números hasta él.
numero = int(input("Número positivo: "))
if numero <= 0:  # Comprobación sencilla del requisito.
    print("Debe ser positivo")
else:
    suma = 0  # Inicializar antes de comenzar a sumar.
    for i in range(1, numero + 1):  # +1 incluye el último número.
        suma += i  # Guardamos la suma parcial de cada vuelta.
    print(f"Suma: {suma}")  # Fuera del for: solo se muestra el total.
# Pruebas: 3 -> 6; 5 -> 15; 10 -> 55; 100 -> 5050.
