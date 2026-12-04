# 04 · Listas

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](teoria/teoria.py)**
[Índice general](../README.md) · [Teoría de Zona Python](https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_listas/) · [E04 oficiales](https://angoies.github.io/zonaPython/Bl.01/ejercicios/04_ejercicios/)

## 1. Crear, consultar y modificar
Una lista almacena varios valores ordenados y permite duplicados. Se crea con [] y es mutable (a diferencia de str).
```python
puertos = [22, 80, 443, 8080]
print(type(puertos))   # list
print(puertos[0])     # 22: primer elemento
print(puertos[-1])    # 8080: último elemento
print(len(puertos))   # 4: cantidad
print(puertos[1:3])   # [80, 443]: fin excluido
print(puertos[::-1])  # copia invertida
puertos[0] = 2222     # cambia directamente el elemento
```
Los índices empiezan en cero; el último índice positivo es len(lista)-1. IndexError si accedes a una posición inexistente. Los cortes crean listas nuevas; asignar otra variable a la misma lista no hace una copia.

## 2. Listas vacías y recorridos
```python
usuarios = []
if usuarios:  # Equivale a len(usuarios) != 0
    print("Hay usuarios")
else:
    print("Lista vacía")
servidores = ["SRV01", "SRV02", "FW01"]
for servidor in servidores:
    print(servidor)  # Valores directamente
for i in range(len(servidores)):
    print(f"{i}: {servidores[i]}")  # Índice y valor
```
Incluso [0] y [""] son listas verdaderas porque contienen un elemento.

## 3. Buscar elementos
```python
ips = ["192.168.1.1", "10.0.0.1"]
ip = input("IP: ")
if ip in ips:
    print(ips.index(ip))  # Primera posición coincidente
else:
    print("No encontrada")
```
in devuelve bool; index devuelve la primera posición o genera ValueError. 22 y "22" son distintos. count cuenta coincidencias (ampliación).
Alternativa avanzada, que estudiaremos en excepciones:
```python
try:
    print(ips.index(ip))
except ValueError:
    print("No encontrada")
```

## 4. Métodos de listas: tabla para el examen
| Método | Para qué sirve | Ejemplo |
|---|---|---|
| append(x) | Añadir al final | usuarios.append("ana") |
| insert(i,x) | Insertar en posición | usuarios.insert(1,"luis") |
| pop() | Quitar y devolver último | eliminado = usuarios.pop() |
| pop(i) | Quitar y devolver por índice | eliminado = usuarios.pop(0) |
| remove(x) | Quitar primera coincidencia | usuarios.remove("ana") |
| clear() | Vaciar | usuarios.clear() |
| sort() | Orden ascendente | edades.sort() |
| sort(reverse=True) | Orden descendente | edades.sort(reverse=True) |
| reverse() | Invertir orden actual | edades.reverse() |
| index(x) | Posición de primera coincidencia | usuarios.index("ana") |
| count(x) | Contar coincidencias | usuarios.count("ana") |

append, insert, remove, clear, sort y reverse modifican la lista y devuelven None. No escribas edades = edades.sort(). pop sí devuelve lo eliminado. Antes de pop verifica que haya elementos; antes de remove o index comprueba con in.
```python
edades = [34, 18, 55, 21, 40]
edades.sort()  # [18, 21, 34, 40, 55]
edades.reverse()  # [55, 40, 34, 21, 18]
```
reverse por sí solo no ordena. sorted(edades) crea una nueva lista ordenada (ampliación).

## 5. split: convertir texto en lista
```python
texto = input("Usuarios separados por comas: ")
usuarios = texto.split(",")  # Cada fragmento sigue siendo str
for usuario in usuarios:
    print(usuario.strip())  # Quita espacios de los extremos (ampliación)
```
Ejemplo: ana,luis,marta -> ["ana", "luis", "marta"]. split(";") separa por punto y coma. split() sin argumento separa por espacios en blanco.

## 6. Convertir números y calcular una media
```python
lectura = input("Notas separadas por ;: ")
notas = lectura.split(";")  # ["5", "7.5", "8", "6"]
suma = 0
for nota in notas:
    suma += float(nota)  # Convertir cada texto antes de sumar
media = suma / len(notas)
print(f"Media: {media:.2f}")  # 6.62 (formato de Python para 6.625)
```
Se presupone al menos una nota numérica y ninguna entrada vacía. Una entrada como "" produce [""] con split(";"), no []. Evita dividir entre cero cuando construyas una lista vacía. Para sumar una lista ya numérica puedes usar sum(), y para extremos min() y max() (ampliación).

## 7. Comprensión de listas
```python
numeros = ["10", "20", "30", "40"]
enteros = [int(x) for x in numeros]
print(enteros)  # [10, 20, 30, 40]
```
Equivale a:
```python
enteros = []
for x in numeros:
    enteros.append(int(x))
```
La expresión antes del for determina qué se añade. Las comprensiones se usan para crear listas, no para imprimir elementos por efectos secundarios. Para mostrar valores usa for normal.

## 8. Ejercicios E04
1. [Crear y consultar](ejercicios/E04_ejercicio1.py)
2. [Modificar usuarios](ejercicios/E04_ejercicio2.py)
3. [Buscar IP](ejercicios/E04_ejercicio3.py)
4. [Posición de IP](ejercicios/E04_ejercicio4.py)
5. [Ordenar edades](ejercicios/E04_ejercicio5.py)
6. [Usuarios separados por comas](ejercicios/E04_ejercicio6.py)
7. [Media de notas](ejercicios/E04_ejercicio7.py)
8. [Comprensión de listas](ejercicios/E04_ejercicio8.py)
 
[Ejemplo de métodos](ejemplos/01_metodos.py) · [Reto monitorización con listas](ejercicios-extra/01_monitor_lista.py) · [Test y respuestas](repaso.md)

Los enunciados están resumidos del temario oficial. remove, count, sorted, strip, sum, min y max se incluyen como ampliación útil para examen.
