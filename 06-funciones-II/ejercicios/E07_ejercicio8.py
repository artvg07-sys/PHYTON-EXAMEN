# EJERCICIO ADICIONAL 8 — Crear lista de puertos
# Objetivo: leer puertos separados por espacios y convertirlos a enteros.
def convertir_puertos(texto):
    puertos = []
    for elemento in texto.split():
        puertos.append(int(elemento))
    return puertos


lectura = input("Puertos separados por espacios: ")
print(convertir_puertos(lectura))
# Prueba: 22 80 443 -> [22, 80, 443].
# Se suponen enteros válidos; el ejercicio no exige comprobar el intervalo.
