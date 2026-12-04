# Módulo reutilizable: define funciones sin pedir datos ni imprimir al importar.
def sumaLista(lista):
    suma = 0
    for x in lista:
        suma += x
    return suma


def media(lista):
    # Se supone lista numérica no vacía, igual que en el ejemplo oficial.
    return sumaLista(lista) / len(lista)
