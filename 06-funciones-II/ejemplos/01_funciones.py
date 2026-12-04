# Ejemplos básicos ejecutables: parámetros, llamadas y return.
def imprime_linea(letra="-", longitud=25):
    print(letra * longitud)


def imprime_cabecera(titulo):
    imprime_linea("+", 10)
    print(titulo)
    imprime_linea("-", 10)


def sumaLista(lista):
    suma = 0
    for valor in lista:
        suma += valor
    return suma


def media(lista):
    if not lista:
        return None
    return sumaLista(lista) / len(lista)


imprime_cabecera("Ventas")
ventas = [1, 2, 3, 4, 5]
print("Suma:", sumaLista(ventas))  # 15
print("Media:", media(ventas))  # 3.0
imprime_linea(longitud=10, letra="=")
