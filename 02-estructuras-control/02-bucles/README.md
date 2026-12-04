# 03 · Estructuras repetitivas (bucles)

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](teoria/teoria.py)**
[Volver al índice](../../README.md) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/02_intro_python_estructuras_bucles/)

## 1. Elegir el bucle
Un bucle repite instrucciones; cada vuelta es una iteración. Usa for para recorrer secuencias o repetir una cantidad conocida; while cuando la repetición depende de una condición.

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4 (uno por línea)
```
i toma automáticamente un valor nuevo en cada vuelta. No hay que incrementarla manualmente. El bloque termina al agotar la secuencia.

## 2. range(inicio, fin, paso)
El límite final NO está incluido. Por defecto inicio=0 y paso=1. El paso no puede ser cero.

| Expresión | Valores |
|---|---|
| range(5) | 0,1,2,3,4 |
| range(1,6) | 1,2,3,4,5 |
| range(1,11) | 1 a 10 |
| range(0,10,2) | 0,2,4,6,8 |
| range(10,0,-1) | 10 a 1 |
| range(5,1) | Ninguno |

Para contar del 1 al n: range(1,n+1).
```python
for i in range(1, 6):
    print(f"Comprobando SRV0{i}")  # SRV01 hasta SRV05; simulación
```
print(i, end=" ") separa las impresiones con espacios en vez de saltos de línea; print() después del bucle añade un salto.

## 3. Contador y acumulador
Inicializa ambos antes del bucle, nunca dentro si necesitas conservar el resultado.
```python
contador = 0
suma = 0
for i in range(1, 6):
    contador += 1  # Cuenta una iteración
    suma += i      # Añade el valor actual
print(contador, suma)  # 5 15
```
| i | contador | suma |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 6 |
| 4 | 4 | 10 |
| 5 | 5 | 15 |

+= es una forma abreviada: suma += i equivale a suma = suma + i. Para una media: suma / contador (solo si contador > 0). Para contar alertas, incrementa el contador dentro de un if, únicamente cuando corresponda.

## 4. while
Comprueba una condición antes de cada vuelta. Puede no ejecutar ninguna si empieza siendo falsa.
```python
numero = 1
while numero <= 5:
    print(numero)
    numero += 1  # Actualiza la variable para que termine
```
Al llegar a 6 la condición es falsa y termina. Si olvidas actualizar numero, imprimirás 1 indefinidamente. Ctrl+C en la terminal permite interrumpir un bucle infinito.

## 5. Repetir hasta un valor centinela
```python
numero = int(input("Número (0 para salir): "))
while numero != 0:
    print(numero)
    numero = int(input("Otro número: "))
print("Fin")
```
El cero actúa como señal de salida y no se procesa. Es importante volver a pedir el dato dentro del bucle.

## 6. while True y break
```python
while True:
    numero = int(input("Número: "))
    if numero == 0:
        break
    print(numero)
print("Fin")
```
while True repite indefinidamente hasta que una instrucción como break lo interrumpa. break sale del bucle más cercano; no termina necesariamente el programa. Útil para menús.

## 7. continue
```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)  # 1,2,4,5
```
continue salta el resto de la vuelta actual. Si sustituyes continue por break, solo se imprimen 1 y 2. En un while cuidado con saltar la actualización de la condición.

## 8. Recorrer cadenas
```python
texto = "SRV01"
for caracter in texto:
    print(caracter)
for i in range(len(texto)):
    print(f"{i}: {texto[i]}")
```
El primer for obtiene directamente caracteres; el segundo recorre índices. len devuelve 5; range(5) genera posiciones 0 a 4.

## 9. Bucles anidados
```python
for servidor in range(1, 4):
    for disco in range(1, 3):
        print(f"Servidor {servidor} - Disco {disco}")
```
Por cada vuelta exterior se recorre todo el bucle interior. En este ejemplo: 3 x 2 = 6 mensajes. Orden: (1,1),(1,2),(2,1),(2,2),(3,1),(3,2).

## 10. Ejercicios E03 trabajados
1. [Contar de 0 a 9](ejercicios/E03_ejercicio1.py)
2. [Contar de 1 a 10](ejercicios/E03_ejercicio2.py)
3. [Sumar de 1 a n](ejercicios/E03_ejercicio3.py)
4. [Pedir números hasta cero sin break](ejercicios/E03_ejercicio4.py)
5. [Pedir números hasta cero con break](ejercicios/E03_ejercicio5.py)
6. [Recorrer caracteres](ejercicios/E03_ejercicio6.py)
7. [Mostrar posiciones y caracteres](ejercicios/E03_ejercicio7.py)

[Ejemplos de bucles](ejemplos/02_bucles.py) · [Menú repetitivo](ejercicios-extra/01_menu.py) · [Monitor de varios servidores](ejercicios-extra/02_monitor_varios.py)

## Fallos frecuentes
- range(1,10) no incluye 10.
- Reiniciar suma dentro del bucle pierde lo acumulado.
- No incrementar la variable de un while puede provocar un bucle infinito.
- Confundir continue (siguiente vuelta) y break (salir).
- Colocar un print de resultado final dentro del bucle cuando solo debe mostrarse una vez.
- Dividir entre cero al calcular medias.

Enunciados resumidos según las sesiones de estudio. Los ejercicios básicos suponen entradas válidas, salvo las validaciones expresas.
