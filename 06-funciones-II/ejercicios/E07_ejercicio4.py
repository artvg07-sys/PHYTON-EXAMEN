# EJERCICIO ADICIONAL 4 — Validar entero entre 1 y 10
# Objetivo: devolver un booleano que compruebe ambos límites.
def numero_valido(numero):
    return 1 <= numero <= 10


numero = int(input("Número: "))
print(numero_valido(numero))
# Pruebas: 1, 5, 10 -> True; 0, 11 -> False.
