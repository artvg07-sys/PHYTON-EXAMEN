# 01 · Introducción a Python

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](teoria/teoria.py)**

[Volver al índice](../README.md) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/01_intro_python/)

## 1. Entorno y variables
En VS Code, guarda el archivo con Ctrl+S y usa Run Python File in Terminal. En Linux: `python3 archivo.py`; Windows: `python archivo.py`. Para comprobar la versión: `python --version` o `python3 --version`. No necesitas Live Server.

Una variable da nombre a un valor. Python determina el tipo en tiempo de ejecución. `=` asigna; `==` compara. Los comentarios empiezan con #. Usa cuatro espacios para indentar bloques.

| Tipo | Ejemplo | Uso |
|---|---|---|
| str | "SRV01" | Texto |
| int | 22 | Entero |
| float | 36.5 | Decimal |
| bool | True, False | Lógico |
| NoneType | None | Ausencia de valor |

```python
servidor = "SRV01"
puerto = 22
print(servidor)  # SRV01: contenido
print("servidor")  # servidor: texto literal
print(type(puerto))  # <class 'int'>
```

## 2. Cadenas
Las cadenas son inmutables: los métodos devuelven un nuevo texto, no cambian la variable original.
```python
texto = "SRV01"
print(texto.lower())  # srv01
print(texto)  # SRV01
texto = texto.lower()  # Guardar el cambio
print(texto.upper())  # SRV01
print(texto.replace("01", "02"))  # srv02
print(len(texto))  # 5
print(texto[0])  # s
print(texto[-1])  # 1
print(texto[:3])  # srv
print(texto[3:])  # 01
print(texto[::-1])  # 10vrs
print("srv" in texto)  # True
print("ftp" not in texto)  # True
```
Los índices empiezan en 0. En `texto[inicio:fin:paso]`, fin se excluye. Los espacios cuentan en len. Un índice fuera de rango produce IndexError; un corte puede llegar hasta el final sin error. Las búsquedas distinguen mayúsculas; usa lower() para normalizar.

```python
host = "srv01"
dominio = "empresa.local"
print(host + "." + dominio)  # Concatenación
print(f"{host}.{dominio}")  # f-string
print(f"{36.5678:.2f}")  # 36.57: formato, no cambia el valor original
```

## 3. Booleanos y comparaciones

| Operador | Significado |
|---|---|
| == / != | Igual / distinto |
| > / < | Mayor / menor |
| >= / <= | Mayor o igual / menor o igual |
| and | Ambas condiciones |
| or | Al menos una |
| not | Invierte la condición |

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

```python
activo = True
if activo:
    print("Encendido")
else:
    print("Apagado")
print("Fin")  # Fuera de la condición: siempre se ejecuta
```
True y False no llevan comillas. "False" es texto y no equivale al booleano False.

## 4. Entrada y conversión (importante para examen)
input() siempre devuelve str. Si el usuario escribe 10 y 5, sumar los textos produce "105"; convertir ambos a int antes de sumar produce 15.
```python
nombre = input("Nombre: ")
edad = int(input("Edad: "))
precio = float(input("Precio: "))
print(f"{nombre}, el año que viene: {edad + 1}")
print(f"Precio: {precio:.2f}")
```
- int("25") -> 25; int("25.5") -> ValueError.
- float("25.5") -> 25.5; float("25,5") -> ValueError.
- int(25.9) -> 25 (trunca hacia cero).
- str(22) -> "22"; permite concatenarlo con texto.
- bool(0) y bool("") -> False; bool("False") -> True porque no está vacío.
- Una f-string permite insertar números sin convertirlos manualmente.

| Operación (a=10, b=3) | Resultado |
|---|---|
| a+b | 13 |
| a-b | 7 |
| a*b | 30 |
| a/b | 3.333... |
| a//b | 3 |
| a%b | 1 |
| a**b | 1000 |

// redondea hacia abajo; % es el resto, no un porcentaje. Para calcular porcentaje: parte / total * 100. No dividas entre cero.

## 5. Ejercicios E01 trabajados en clase de repaso
Cada archivo tiene enunciado resumido, razonamiento, comentarios y pruebas.
1. [Variables y tipos](ejercicios/E01_ejercicio1.py)
2. [Cadenas](ejercicios/E01_ejercicio2.py)
3. [Booleanos](ejercicios/E01_ejercicio3.py)
4. [Importe de compra](ejercicios/E01_ejercicio4.py)
5. [Edad aproximada](ejercicios/E01_ejercicio5.py)

## 6. Ejercicios adicionales
[Ejemplos de sintaxis](ejemplos/01_basicos.py) · [CPU y RAM](ejercicios-extra/01_recursos.py) · [Almacenamiento](ejercicios-extra/02_almacenamiento.py) · [Repaso de temperatura y usuarios](ejercicios-extra/03_repaso.py)

Los enunciados están reconstruidos a partir de las sesiones de estudio, no son una transcripción de la web. Las entradas de los ejercicios básicos se suponen válidas salvo indicación contraria.
