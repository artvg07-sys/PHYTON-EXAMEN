# EJERCICIO ADICIONAL 5 — Solicitar número hasta que sea válido
# Objetivo: repetir la entrada mientras esté fuera de 1 a 10.
def solicitar_numero():
    numero = int(input("Número entre 1 y 10: "))
    while numero < 1 or numero > 10:
        numero = int(input("Incorrecto. Introduce otro: "))
    return numero  # Sale del bucle y devuelve el número válido.


resultado = solicitar_numero()
print("Número válido:", resultado)
# Prueba: 0, 11, 7 -> devuelve 7. Se supone entrada entera.
