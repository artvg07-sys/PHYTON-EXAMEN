# Ejemplos básicos de bucles, sin entradas.
for i in range(1, 6):
    print(i, end=" ")
print()
# Contador y acumulador.
contador = 0
suma = 0
for i in range(1, 6):
    contador += 1
    suma += i
print(f"Contador: {contador}; suma: {suma}")
# while con incremento.
numero = 1
while numero <= 5:
    print(numero)
    numero += 1
# Saltar el tres.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
# Terminar antes de imprimir el tres.
for i in range(1, 6):
    if i == 3:
        break
    print(i)
# Cada servidor tiene dos discos (simulación).
for servidor in range(1, 4):
    for disco in range(1, 3):
        print(f"Servidor {servidor} - Disco {disco}")
