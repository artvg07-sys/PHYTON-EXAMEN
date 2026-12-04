# PHYTON-EXAMEN · Apuntes de Python para 2º ASIR

Material de estudio y consulta durante el examen, según las normas del profesor. Python 3.10+ para match/case. Los ejercicios básicos no necesitan dependencias externas; P02 utiliza requests para la API, o datos locales sin conexión. Referencia: [Zona Python](https://angoies.github.io/zonaPython/Bl.01/01_intro_python/).

## Teoría desarrollada por temas

- [Introducción a Python — explicación completa, ejemplos y resultados](01-introduccion/teoria/teoria.py)
- [Estructuras selectivas — explicación completa, ejemplos y resultados](02-estructuras-control/01-selectivas/teoria/teoria.py)
- [Bucles — explicación completa, ejemplos y resultados](02-estructuras-control/02-bucles/teoria/teoria.py)
- [Listas — explicación completa, ejemplos y resultados](03-listas/teoria/teoria.py)

Cada carpeta `teoria/` contiene un archivo `teoria.py` con apuntes extensos, con el mismo enfoque paso a paso de las sesiones de estudio. Este README único reúne la chuleta y todos los resúmenes de tema.

- [Diccionarios — explicación completa, ejemplos y resultados](04-diccionarios/teoria/teoria.py)

- [Funciones I — módulos y funciones existentes](05-funciones-I/teoria/teoria.py)

- [Funciones II — creación de funciones, return y módulos propios](06-funciones-II/teoria/teoria.py)

- [Excepciones I y II — try, except, else, finally y raise](07-excepciones/teoria/teoria.py)

## Índice
| Tema | Apuntes | Ejercicios |
|---|---|---|
| Introducción | [Teoría](01-introduccion/teoria/teoria.py) | [E01 (5)](01-introduccion/ejercicios/) |
| Selectivas | [Teoría](02-estructuras-control/01-selectivas/teoria/teoria.py) | [E02 (5)](02-estructuras-control/01-selectivas/ejercicios/) |
| Bucles | [Teoría](02-estructuras-control/02-bucles/teoria/teoria.py) | [E03 (7)](02-estructuras-control/02-bucles/ejercicios/) |
| Listas | [Teoría](03-listas/teoria/teoria.py) | [E04 (8)](03-listas/ejercicios/) |
| Diccionarios | [Resumen](04-diccionarios/teoria/teoria.py) | [E05 (6)](04-diccionarios/ejercicios/) |
| Funciones I | [Resumen](05-funciones-I/teoria/teoria.py) | [E06 (4)](05-funciones-I/ejercicios/) |
| Funciones II | [Resumen](06-funciones-II/teoria/teoria.py) | [E07 (10)](06-funciones-II/ejercicios/) |
| Excepciones I y II | [Teoría](07-excepciones/teoria/teoria.py) | [E08 (5)](07-excepciones/ejercicios/) |
| Repaso | [Preguntas y respuestas](#resumen-9) | [Simulacro](repaso/simulacro.py) |

50 ejercicios E01–E08 resueltos, más ejemplos y retos ASIR. P01 y P02 incorporadas. Pendientes de desarrollar: estructuras combinadas (apartado específico), linter, testing, documentación, debug, ficheros I y II y expresiones regulares. Los enunciados E01–E03 son resúmenes de nuestras sesiones; E04–E08 se han cotejado con el temario oficial. Cada ejercicio incluye comentarios y pruebas propuestas.

## Simulacro de examen modular

[Enunciado y puntuación](examen/enunciado.md) · [main.py](examen/main.py) · [funciones.py](examen/funciones.py) · [listas.py](examen/listas.py) · [Comprobaciones](examen/comprobar.py) · [Solución (consultar al acabar)](examen/solucion/)

Simulacro original de 75 minutos y 10 puntos: inventario de incidencias, búsqueda, filtros opcionales, estadísticas, diccionarios anidados, validación con raise y menú con try/except.

```bash
python3 examen/main.py
python3 examen/comprobar.py
# Solo al terminar:
python3 examen/comprobar.py --solucion
python3 examen/solucion/main.py
```

Las plantillas están incompletas intencionadamente. Las pruebas verifican las siete funciones; el menú debe probarse manualmente.

## Buscar un ejercicio por su objetivo
### Introducción
- [E01.1 · Variables y tipos](01-introduccion/ejercicios/E01_ejercicio1.py)
- [E01.2 · Cadenas](01-introduccion/ejercicios/E01_ejercicio2.py)
- [E01.3 · Booleanos](01-introduccion/ejercicios/E01_ejercicio3.py)
- [E01.4 · Compra](01-introduccion/ejercicios/E01_ejercicio4.py)
- [E01.5 · Edad aproximada](01-introduccion/ejercicios/E01_ejercicio5.py)

### Selectivas
- [E02.1 · Mayoría de edad](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio1.py)
- [E02.2 · Positivo/negativo/cero](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio2.py)
- [E02.3 · Acceso edad y saldo](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio3.py)
- [E02.4 · Comparar números](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio4.py)
- [E02.5 · Menú match](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio5.py)

### Bucles
- [E03.1 · Contar 0–9](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio1.py)
- [E03.2 · Contar 1–10](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio2.py)
- [E03.3 · Suma de 1 a n](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio3.py)
- [E03.4 · Hasta cero sin break](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio4.py)
- [E03.5 · Hasta cero con break](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio5.py)
- [E03.6 · Recorrer palabra](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio6.py)
- [E03.7 · Índices y caracteres](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio7.py)

### Listas
- [E04.1 · Crear y consultar](03-listas/ejercicios/E04_ejercicio1.py)
- [E04.2 · Modificar usuarios](03-listas/ejercicios/E04_ejercicio2.py)
- [E04.3 · Buscar IP](03-listas/ejercicios/E04_ejercicio3.py)
- [E04.4 · Posición de IP](03-listas/ejercicios/E04_ejercicio4.py)
- [E04.5 · Ordenar edades](03-listas/ejercicios/E04_ejercicio5.py)
- [E04.6 · Separar usuarios](03-listas/ejercicios/E04_ejercicio6.py)
- [E04.7 · Media de notas](03-listas/ejercicios/E04_ejercicio7.py)
- [E04.8 · Comprensión](03-listas/ejercicios/E04_ejercicio8.py)

Retos: [disco](01-introduccion/ejercicios-extra/02_almacenamiento.py), [CPU/RAM](02-estructuras-control/01-selectivas/ejercicios-extra/01_monitor_servidor.py), [menú repetitivo](02-estructuras-control/02-bucles/ejercicios-extra/01_menu.py), [monitor con acumulador](02-estructuras-control/02-bucles/ejercicios-extra/02_monitor_varios.py), [monitor con listas](03-listas/ejercicios-extra/01_monitor_lista.py), [test listas](03-listas/repaso.md).

### Diccionarios
- [E05.1 · Crear diccionario](04-diccionarios/ejercicios/E05_ejercicio1.py)
- [E05.2 · Consultar elementos](04-diccionarios/ejercicios/E05_ejercicio2.py)
- [E05.3 · Modificar y añadir](04-diccionarios/ejercicios/E05_ejercicio3.py)
- [E05.4 · Buscar clave](04-diccionarios/ejercicios/E05_ejercicio4.py)
- [E05.5 · Recorrer pares](04-diccionarios/ejercicios/E05_ejercicio5.py)
- [E05.6 · Utilizar get](04-diccionarios/ejercicios/E05_ejercicio6.py)

[Reto inventario](04-diccionarios/ejercicios-extra/01_inventario.py) · [Test diccionarios](04-diccionarios/repaso.md)

### Funciones I
- [E06.1 · Directorio actual](05-funciones-I/ejercicios/E06_ejercicio1.py)
- [E06.2 · Contenido de /tmp](05-funciones-I/ejercicios/E06_ejercicio2.py)
- [E06.3 · Crear directorio](05-funciones-I/ejercicios/E06_ejercicio3.py)
- [E06.4 · Renombrar informe](05-funciones-I/ejercicios/E06_ejercicio4.py)

[Reto inventario de directorio](05-funciones-I/ejercicios-extra/01_inventario_directorio.py) · [Test resuelto](05-funciones-I/repaso.md)

### Funciones II
- [E07.1 · Información de servidor](06-funciones-II/ejercicios/E07_ejercicio1.py)
- [E07.2 · Estado Up/Down](06-funciones-II/ejercicios/E07_ejercicio2.py)
- [E07.3 · Validar puerto](06-funciones-II/ejercicios/E07_ejercicio3.py)
- [E07.4 · Validar número 1-10](06-funciones-II/ejercicios/E07_ejercicio4.py)
- [E07.5 · Solicitar número válido](06-funciones-II/ejercicios/E07_ejercicio5.py)
- [E07.6 · Validar contraseña ficticia](06-funciones-II/ejercicios/E07_ejercicio6.py)
- [E07.7 · Comprobar IP bloqueada](06-funciones-II/ejercicios/E07_ejercicio7.py)
- [E07.8 · Convertir lista de puertos](06-funciones-II/ejercicios/E07_ejercicio8.py)
- [E07.9 · Mostrar servicios](06-funciones-II/ejercicios/E07_ejercicio9.py)
- [E07.10 · Mostrar servicios y puertos](06-funciones-II/ejercicios/E07_ejercicio10.py)

[Reto monitor modular](06-funciones-II/ejercicios-extra/01_monitor_funciones.py) · [Test resuelto](06-funciones-II/repaso.md)

### Excepciones I y II
- [E08.1 · Conversión a entero](07-excepciones/ejercicios/E08_ejercicio1.py)
- [E08.2 · División](07-excepciones/ejercicios/E08_ejercicio2.py)
- [E08.3 · Crear directorio](07-excepciones/ejercicios/E08_ejercicio3.py)
- [E08.4 · Acceso a lista](07-excepciones/ejercicios/E08_ejercicio4.py)
- [E08.5 · Consultar diccionario](07-excepciones/ejercicios/E08_ejercicio5.py)

[Ejemplo try/except](07-excepciones/ejemplos/01_try_except.py) · [Ejemplo raise con sensores](07-excepciones/ejemplos/02_raise_sensores.py) · [Reto de puertos](07-excepciones/ejercicios-extra/01_validador_puertos.py) · [Test resuelto](07-excepciones/repaso.md)

## Prácticas oficiales de Ango

- [P01: inventario Linux](ejercicios%20ango/ejercicios-P01.py) — lista de servidores, búsqueda, filtros, estadísticas, servicios y menú con excepciones.
- [P02: catálogo DummyJSON](ejercicios%20ango/ejercicios-P02.py) — API, filtros, estadísticas, reseñas y alertas. [Datos originales de ejemplo](ejercicios%20ango/datos_productos.py).

Ejecutar desde la raíz:

```bash
python3 'ejercicios ango/ejercicios-P01.py' --test
python3 'ejercicios ango/ejercicios-P02.py' --test
python3 'ejercicios ango/ejercicios-P02.py' --local
```

Los archivos incluyen comprobaciones locales; la ejecución de esas pruebas no está certificada aquí.

## Chuleta de sintaxis
### Variables, entrada y salida
```python
nombre = "SRV01"  # str
puerto = 22  # int
temperatura = 36.5  # float
activo = True  # bool
sin_dato = None
nombre = input("Nombre: ")  # siempre str
cantidad = int(input("Cantidad: "))
precio = float(input("Precio: "))
print(type(precio))
print(f"{nombre}: {precio:.2f} €")
```
input siempre devuelve texto. "10"+"5" = "105"; 10+5 = 15. float admite punto decimal, no coma. bool("False") es True por ser una cadena no vacía.

### Cadenas (texto = "SRV01")
| Código | Resultado |
|---|---|
| texto.lower() | srv01 |
| texto.upper() | SRV01 |
| texto.replace("01","02") | SRV02 |
| len(texto) | 5 |
| texto[0] | S |
| texto[-1] | 1 |
| texto[:3] | SRV |
| texto[3:] | 01 |
| texto[::-1] | 10VRS |
| "srv" in texto.lower() | True |

Las cadenas son inmutables: guarda el resultado con texto = texto.lower(). Para concatenar texto y números usa str() o f-string.

### Operadores
| Operador | Ejemplo | Resultado |
|---|---|---|
| = | a = 10 | Asigna |
| == / != | 10 == 10 | True |
| >= / <= | 10 >= 10 | True |
| > / < | 10 < 3 | False |
| +, -, * | 10 * 3 | 30 |
| / | 10 / 3 | 3.333... |
| // | 10 // 3 | 3 |
| % | 10 % 3 | 1 |
| ** | 2 ** 3 | 8 |
| and | True and False | False |
| or | True or False | True |
| not | not False | True |

### Plantilla: condición doble
```python
edad = int(input("Edad: "))
if edad >= 18:
    print("Permitido")
else:
    print("Denegado")
```
Usa and si deben cumplirse todos los requisitos, or si basta uno. Par: numero % 2 == 0.

### Plantilla: clasificar niveles
```python
nota = float(input("Nota: "))
if nota >= 9:
    print("Sobresaliente")
elif nota >= 7:
    print("Notable")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")
```
Suponemos 0–10. Solo se ejecuta la primera rama verdadera; con if independientes pueden ejecutarse varias.

### Plantilla: menú
```python
opcion = input("1. Crear / 2. Salir: ")
match opcion:
    case "1":
        print("Crear")
    case "2":
        print("Salir")
    case _:
        print("Incorrecta")
```
Si conviertes a int, usa case 1 sin comillas.

### Plantilla: for, contador, acumulador y media
```python
n = int(input("Cantidad: "))
if n > 0:
    suma = 0
    contador = 0
    for i in range(n):
        valor = float(input("Valor: "))
        suma += valor
        if valor >= 80:
            contador += 1
    print(f"Media: {suma / n:.2f}")
    print("Alertas:", contador)
```
range(n) va de 0 a n-1; range(1,n+1) incluye n; range(0,10,2) genera 0,2,4,6,8. Inicializa acumuladores fuera del bucle. No dividas entre cero.

### Plantilla: while hasta cero
```python
numero = int(input("Número: "))
while numero != 0:
    print(numero)
    numero = int(input("Otro número: "))
```
Alternativa:
```python
while True:
    numero = int(input("Número: "))
    if numero == 0:
        break
    print(numero)
```
break termina el bucle; continue salta la iteración. Ctrl+C detiene un bucle infinito.

### Plantilla: listas
```python
puertos = [22, 80, 443]
puertos[0] = 2222  # Reemplazar
puertos.append(8080)  # Añadir al final
puertos.insert(1, 53)  # Insertar en posición
if 443 in puertos:
    print(puertos.index(443))  # Buscar posición
if puertos:
    eliminado = puertos.pop()  # Quitar y devolver último
for puerto in puertos:
    print(puerto)
for i in range(len(puertos)):
    print(i, puertos[i])
puertos.sort()  # Ordenar ascendente
puertos.reverse()  # Invertir orden actual
```
| Necesidad | Sintaxis |
|---|---|
| Primero / último | lista[0] / lista[-1] |
| Cantidad | len(lista) |
| Extraer intervalo | lista[1:3] (fin excluido) |
| Lista vacía | if not lista: |
| Quitar por valor | lista.remove(x) (comprueba con in) |
| Quitar por posición | lista.pop(i) |
| Vaciar | lista.clear() |
| Contar valor | lista.count(x) |
| Orden descendente | lista.sort(reverse=True) |
| Dividir texto | texto.split(";") |
| Convertir cada valor | [int(x) for x in lista] |

No hagas lista = lista.sort(): sort devuelve None. index/remove pueden dar ValueError si no existe el valor; pop puede dar IndexError. reverse no ordena. split devuelve textos, aunque parezcan números.

### Plantilla: leer notas separadas y calcular media
```python
lectura = input("Notas separadas por ;: ")
notas = lectura.split(";")
suma = 0
for nota in notas:
    suma += float(nota)
print(f"Media: {suma / len(notas):.2f}")
```
Supone al menos una nota numérica y ningún fragmento vacío. Alternativa: notas = [float(x) for x in lectura.split(";")]; media = sum(notas)/len(notas).

### Plantilla: diccionarios

```python
servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
print(servidor["nombre"])
print(servidor.get("ram", "No disponible"))
servidor["cpu"] = 85  # Añadir
servidor.update({"puerto": 443})  # Modificar
if "ip" in servidor:
    print(servidor["ip"])
for clave, valor in servidor.items():
    print(f"{clave} => {valor}")
```
| Necesidad | Código |
|---|---|
| Consultar sin KeyError | d.get(clave, defecto) |
| Buscar clave | clave in d |
| Buscar valor | valor in d.values() |
| Recorrer claves | for clave in d: |
| Recorrer pares | for clave, valor in d.items(): |
| Añadir/modificar | d[clave] = valor |
| Actualizar | d.update({"clave": valor}) |
| Obtener claves y valores | d.keys() / d.values() |
| Eliminar y devolver | d.pop(clave) |
| Vaciar | d.clear() |

Las claves son únicas. Las vistas keys(), values() e items() reflejan cambios. No asignes d = d.update(...). get no añade claves.

### Plantilla: módulos y funciones (os)

```python
import os
print(os.getcwd())  # Ruta de trabajo actual
for nombre in os.listdir():
    print(nombre)  # Lista de nombres, no necesariamente ordenada
```

| Necesidad | Sintaxis |
|---|---|
| Directorio actual | os.getcwd() |
| Listar actual | os.listdir() |
| Listar otro | os.listdir(ruta) |
| Crear carpeta | os.mkdir(ruta) |
| Renombrar | os.rename(origen, destino) |
| Argumentos con nombre | os.rename(dst=destino, src=origen) |
| Construir ruta | os.path.join(carpeta, nombre) |
| Comprobar directorio | os.path.isdir(ruta) |
| Comprobar archivo | os.path.isfile(ruta) |

mkdir y rename devuelven None si funcionan; si fallan lanzan una excepción. No ejecutar operaciones de escritura sobre archivos ajenos o de producción. Las rutas /tmp del E06 son de Linux.

### Plantilla: funciones propias

```python
def puerto_valido(puerto):
    return 1 <= puerto <= 65535

puerto = int(input("Puerto: "))
if puerto_valido(puerto):
    print("Válido")
else:
    print("Incorrecto")
```

```python
def sumaLista(lista):
    suma = 0
    for valor in lista:
        suma += valor
    return suma

def media(lista):
    if not lista:
        return None
    return sumaLista(lista) / len(lista)

resultado = media([5, 7, 9])
print(resultado)  # 7.0
```

| Necesidad | Sintaxis |
|---|---|
| Definir | def nombre(a,b): |
| Invocar | nombre(10,5) |
| Parámetro opcional | def nombre(a,b=0): |
| Argumentos con nombre | nombre(b=5,a=10) |
| Devolver valor | return resultado |
| Importar módulo propio | from utiles import media |

print muestra datos; return devuelve un valor reutilizable y termina la función. Sin return explícito devuelve None. Define antes de llamar; coloca return fuera del for si necesitas procesar toda la lista. Las variables locales no se consultan directamente fuera de la función.

### Plantilla: excepciones

```python
try:
    numero = int(input("Número: "))
    resultado = 100 / numero
except ValueError as error:
    print("Entrada incorrecta:", error)
except ZeroDivisionError:
    print("No se puede dividir entre cero")
else:
    print("Resultado:", resultado)
finally:
    print("Fin del intento")
```

| Instrucción | Cuándo se usa |
|---|---|
| try | Operación que puede fallar |
| except Tipo | Capturar una excepción concreta |
| except Tipo as error | Consultar el objeto de excepción |
| except (Tipo1, Tipo2) | Mismo tratamiento para varios tipos |
| else | try termina normalmente |
| finally | Limpieza al salir de la estructura |
| raise ValueError("Mensaje") | Lanzar un error de validación |

```python
def validar_puerto(puerto):
    if not 1 <= puerto <= 65535:
        raise ValueError("Puerto incorrecto")
    return puerto

try:
    puerto = validar_puerto(int(input("Puerto: ")))
except ValueError as error:
    print("Error:", error)
else:
    print("Puerto válido:", puerto)
```

No confundas return (resultado normal) con raise (excepción). Captura primero los tipos concretos. try no reintenta automáticamente: usa while si se necesita repetir. No modifiques datos hasta validar todos los requisitos.

## Errores habituales
| Error | Causa / solución |
|---|---|
| SyntaxError | Revisar dos puntos, comillas, = frente a == |
| IndentationError | Cuatro espacios por nivel |
| NameError | Variable no definida |
| TypeError | Convertir tipos incompatibles |
| ValueError | Conversión inválida o index/remove inexistente |
| ZeroDivisionError | Comprobar denominador |
| FileExistsError | Ya existe el destino o directorio |
| FileNotFoundError | Origen o directorio padre inexistente |
| PermissionError | Faltan permisos |
| KeyError | Comprobar clave con in o consultar mediante get() |
| IndexError | Comprobar límites y lista vacía |
| Resultado incorrecto | Probar límites, and/or, orden elif, acumuladores |

## Método de examen
1. Identifica entradas, tipos y salidas.
2. Elige condición, bucle o lista según el problema.
3. Inicializa contadores y acumuladores antes del bucle.
4. Escribe cálculo y salida; comprueba casos normales y límites.
5. Ejecuta en VS Code con Run Python File in Terminal o desde terminal: python3 ruta/archivo.py (Linux), python ruta/archivo.py (Windows).

Cada carpeta contiene apuntes, código comentado y casos de prueba. Los monitores son simulaciones con datos introducidos manualmente. Próximo tema: estructuras combinadas (repaso específico), después linter.


# Resúmenes de los temas y repaso general

Se conservan íntegramente los contenidos de los antiguos README de cada carpeta. Los enlaces relativos se han adaptado a la raíz del repositorio.


<a id="resumen-1"></a>

## Resumen 1 · 01-introduccion

## 01 · Introducción a Python

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](01-introduccion/teoria/teoria.py)**

[Volver al índice](#índice) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/01_intro_python/)

### 1. Entorno y variables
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

### 2. Cadenas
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

### 3. Booleanos y comparaciones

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

### 4. Entrada y conversión (importante para examen)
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

### 5. Ejercicios E01 trabajados en clase de repaso
Cada archivo tiene enunciado resumido, razonamiento, comentarios y pruebas.
1. [Variables y tipos](01-introduccion/ejercicios/E01_ejercicio1.py)
2. [Cadenas](01-introduccion/ejercicios/E01_ejercicio2.py)
3. [Booleanos](01-introduccion/ejercicios/E01_ejercicio3.py)
4. [Importe de compra](01-introduccion/ejercicios/E01_ejercicio4.py)
5. [Edad aproximada](01-introduccion/ejercicios/E01_ejercicio5.py)

### 6. Ejercicios adicionales
[Ejemplos de sintaxis](01-introduccion/ejemplos/01_basicos.py) · [CPU y RAM](01-introduccion/ejercicios-extra/01_recursos.py) · [Almacenamiento](01-introduccion/ejercicios-extra/02_almacenamiento.py) · [Repaso de temperatura y usuarios](01-introduccion/ejercicios-extra/03_repaso.py)

Los enunciados están reconstruidos a partir de las sesiones de estudio, no son una transcripción de la web. Las entradas de los ejercicios básicos se suponen válidas salvo indicación contraria.



<a id="resumen-2"></a>

## Resumen 2 · 02-estructuras-control/01-selectivas

## 02 · Estructuras selectivas

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](02-estructuras-control/01-selectivas/teoria/teoria.py)**
[Volver al índice](#índice) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/02_intro_python_estructuras_selectivas/)

Una selectiva permite ejecutar instrucciones dependiendo de si una condición es verdadera o falsa. El signo : abre el bloque y la indentación determina qué instrucciones pertenecen a él. Utiliza cuatro espacios.

### 1. if simple
```python
edad = int(input("Edad: "))  # Convertir para comparar números
if edad >= 18:
    print("Puedes acceder")
print("Fin")  # Se ejecuta siempre
```
Si la edad es 15 solo aparece Fin. Si es 18 aparecen ambos mensajes. No es obligatorio escribir else.

### 2. if / else
```python
cpu = int(input("Uso de CPU: "))
if cpu >= 80:
    print("Alerta")
else:
    print("Normal")
```
Solo se ejecuta una de las dos alternativas. Else no lleva condición.

### 3. Condiciones compuestas
```python
edad = 20
saldo = 100
if edad >= 18 and saldo > 0:
    print("Permitido")
else:
    print("Denegado")
```
and exige ambas condiciones; or exige al menos una; not invierte. Los paréntesis ayudan a expresar agrupaciones. Por ejemplo, `(usuario_correcto and contrasena_correcta) or clave_recuperacion_correcta` representa dos vías de acceso en un ejemplo didáctico.

### 4. Condiciones anidadas
```python
activo = True
temperatura = 85
if activo:
    print("Encendido")
    if temperatura >= 80:
        print("Alerta")
    else:
        print("Temperatura correcta")
else:
    print("Apagado")
```
El if interior solo se evalúa si el servidor está activo. El else exterior se alinea con el if exterior; el interior con el if interior.

### 5. if / elif / else
```python
cpu = int(input("CPU: "))
if cpu >= 90:
    print("Crítico")
elif cpu >= 80:
    print("Alerta")
elif cpu >= 50:
    print("Moderado")
else:
    print("Normal")
```
Se comprueban de arriba abajo y se ejecuta la primera rama verdadera. Para umbrales inferiores, coloca el mayor primero: si cpu=95 y compruebas >=50 antes de >=90, nunca llegarás a crítico. Prueba los límites 49, 50, 79, 80, 89 y 90.

Dos if independientes pueden ejecutarse ambos:
```python
numero = 10
if numero > 5:
    print("Mayor que 5")
if numero > 8:
    print("Mayor que 8")
```
Si cambias el segundo if a elif, solo se imprime Mayor que 5.

### 6. match / case (Python 3.10+)
```python
opcion = int(input("Opción: "))
match opcion:
    case 1:
        print("Crear")
    case 2:
        print("Eliminar")
    case 3:
        print("Salir")
    case _:
        print("Opción incorrecta")
```
match examina un valor; case selecciona un patrón. El guion bajo funciona como alternativa por defecto. Si la opción se lee con input sin int, los case deben ser cadenas ("1", "2"...). No necesita break para impedir que se ejecuten otros case. Este menú no realiza cambios reales en el sistema.

### 7. Ejercicios E02 de las sesiones
1. [Mayoría de edad](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio1.py)
2. [Positivo, negativo o cero](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio2.py)
3. [Acceso con edad y saldo](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio3.py)
4. [Comparar dos números](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio4.py)
5. [Menú match](02-estructuras-control/01-selectivas/ejercicios/E02_ejercicio5.py)

[Ejemplo de selectivas](02-estructuras-control/01-selectivas/ejemplos/01_selectivas.py) · [Reto monitor CPU y RAM](02-estructuras-control/01-selectivas/ejercicios-extra/01_monitor_servidor.py)

### Errores típicos de examen
- Escribir = en lugar de == dentro de una condición.
- Confundir >= con > cuando se incluye el límite.
- Usar or cuando deben cumplirse todos los requisitos.
- Olvidar los dos puntos o la indentación.
- Comparar el texto de input con números sin convertirlo.
- Colocar una condición demasiado general antes de otra más específica en elif.
- Creer que un print fuera del if depende de la condición.

Los enunciados son versiones de lo trabajado en las sesiones, no transcripciones literales.



<a id="resumen-3"></a>

## Resumen 3 · 02-estructuras-control/02-bucles

## 03 · Estructuras repetitivas (bucles)

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](02-estructuras-control/02-bucles/teoria/teoria.py)**
[Volver al índice](#índice) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/02_intro_python_estructuras_bucles/)

### 1. Elegir el bucle
Un bucle repite instrucciones; cada vuelta es una iteración. Usa for para recorrer secuencias o repetir una cantidad conocida; while cuando la repetición depende de una condición.

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4 (uno por línea)
```
i toma automáticamente un valor nuevo en cada vuelta. No hay que incrementarla manualmente. El bloque termina al agotar la secuencia.

### 2. range(inicio, fin, paso)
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

### 3. Contador y acumulador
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

### 4. while
Comprueba una condición antes de cada vuelta. Puede no ejecutar ninguna si empieza siendo falsa.
```python
numero = 1
while numero <= 5:
    print(numero)
    numero += 1  # Actualiza la variable para que termine
```
Al llegar a 6 la condición es falsa y termina. Si olvidas actualizar numero, imprimirás 1 indefinidamente. Ctrl+C en la terminal permite interrumpir un bucle infinito.

### 5. Repetir hasta un valor centinela
```python
numero = int(input("Número (0 para salir): "))
while numero != 0:
    print(numero)
    numero = int(input("Otro número: "))
print("Fin")
```
El cero actúa como señal de salida y no se procesa. Es importante volver a pedir el dato dentro del bucle.

### 6. while True y break
```python
while True:
    numero = int(input("Número: "))
    if numero == 0:
        break
    print(numero)
print("Fin")
```
while True repite indefinidamente hasta que una instrucción como break lo interrumpa. break sale del bucle más cercano; no termina necesariamente el programa. Útil para menús.

### 7. continue
```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)  # 1,2,4,5
```
continue salta el resto de la vuelta actual. Si sustituyes continue por break, solo se imprimen 1 y 2. En un while cuidado con saltar la actualización de la condición.

### 8. Recorrer cadenas
```python
texto = "SRV01"
for caracter in texto:
    print(caracter)
for i in range(len(texto)):
    print(f"{i}: {texto[i]}")
```
El primer for obtiene directamente caracteres; el segundo recorre índices. len devuelve 5; range(5) genera posiciones 0 a 4.

### 9. Bucles anidados
```python
for servidor in range(1, 4):
    for disco in range(1, 3):
        print(f"Servidor {servidor} - Disco {disco}")
```
Por cada vuelta exterior se recorre todo el bucle interior. En este ejemplo: 3 x 2 = 6 mensajes. Orden: (1,1),(1,2),(2,1),(2,2),(3,1),(3,2).

### 10. Ejercicios E03 trabajados
1. [Contar de 0 a 9](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio1.py)
2. [Contar de 1 a 10](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio2.py)
3. [Sumar de 1 a n](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio3.py)
4. [Pedir números hasta cero sin break](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio4.py)
5. [Pedir números hasta cero con break](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio5.py)
6. [Recorrer caracteres](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio6.py)
7. [Mostrar posiciones y caracteres](02-estructuras-control/02-bucles/ejercicios/E03_ejercicio7.py)

[Ejemplos de bucles](02-estructuras-control/02-bucles/ejemplos/02_bucles.py) · [Menú repetitivo](02-estructuras-control/02-bucles/ejercicios-extra/01_menu.py) · [Monitor de varios servidores](02-estructuras-control/02-bucles/ejercicios-extra/02_monitor_varios.py)

### Fallos frecuentes
- range(1,10) no incluye 10.
- Reiniciar suma dentro del bucle pierde lo acumulado.
- No incrementar la variable de un while puede provocar un bucle infinito.
- Confundir continue (siguiente vuelta) y break (salir).
- Colocar un print de resultado final dentro del bucle cuando solo debe mostrarse una vez.
- Dividir entre cero al calcular medias.

Enunciados resumidos según las sesiones de estudio. Los ejercicios básicos suponen entradas válidas, salvo las validaciones expresas.



<a id="resumen-4"></a>

## Resumen 4 · 02-estructuras-control

## Estructuras de control
[Volver al índice general](#índice)

- [01 · Selectivas: if, elif, else, match](#resumen-2)
- [02 · Bucles: for, while, range, break y continue](#resumen-3)

Cada tema incluye teoría, ejemplos, ejercicios resueltos y retos adicionales.

### Teoría desarrollada

- [Selectivas](02-estructuras-control/01-selectivas/teoria/teoria.py)
- [Bucles](02-estructuras-control/02-bucles/teoria/teoria.py)



<a id="resumen-5"></a>

## Resumen 5 · 03-listas

## 04 · Listas

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](03-listas/teoria/teoria.py)**
[Índice general](#índice) · [Teoría de Zona Python](https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_listas/) · [E04 oficiales](https://angoies.github.io/zonaPython/Bl.01/ejercicios/04_ejercicios/)

### 1. Crear, consultar y modificar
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

### 2. Listas vacías y recorridos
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

### 3. Buscar elementos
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

### 4. Métodos de listas: tabla para el examen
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

### 5. split: convertir texto en lista
```python
texto = input("Usuarios separados por comas: ")
usuarios = texto.split(",")  # Cada fragmento sigue siendo str
for usuario in usuarios:
    print(usuario.strip())  # Quita espacios de los extremos (ampliación)
```
Ejemplo: ana,luis,marta -> ["ana", "luis", "marta"]. split(";") separa por punto y coma. split() sin argumento separa por espacios en blanco.

### 6. Convertir números y calcular una media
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

### 7. Comprensión de listas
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

### 8. Ejercicios E04
1. [Crear y consultar](03-listas/ejercicios/E04_ejercicio1.py)
2. [Modificar usuarios](03-listas/ejercicios/E04_ejercicio2.py)
3. [Buscar IP](03-listas/ejercicios/E04_ejercicio3.py)
4. [Posición de IP](03-listas/ejercicios/E04_ejercicio4.py)
5. [Ordenar edades](03-listas/ejercicios/E04_ejercicio5.py)
6. [Usuarios separados por comas](03-listas/ejercicios/E04_ejercicio6.py)
7. [Media de notas](03-listas/ejercicios/E04_ejercicio7.py)
8. [Comprensión de listas](03-listas/ejercicios/E04_ejercicio8.py)
 
[Ejemplo de métodos](03-listas/ejemplos/01_metodos.py) · [Reto monitorización con listas](03-listas/ejercicios-extra/01_monitor_lista.py) · [Test y respuestas](03-listas/repaso.md)

Los enunciados están resumidos del temario oficial. remove, count, sorted, strip, sum, min y max se incluyen como ampliación útil para examen.



<a id="resumen-6"></a>

## Resumen 6 · 04-diccionarios

## 05 · Diccionarios
[Índice general](#índice) · [Teoría completa en Python](04-diccionarios/teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_dict/)

Un diccionario almacena pares de clave y valor. Es mutable y las claves son únicas. Se accede mediante claves, no por posición.

| Necesidad | Sintaxis |
|---|---|
| Crear | d = {"nombre": "SRV01", "puerto": 22} |
| Consultar | d["nombre"] |
| Consultar con defecto | d.get("ram", "No disponible") |
| Añadir/modificar | d["puerto"] = 443 |
| Actualizar | d.update({"puerto": 443}) |
| Buscar clave | "puerto" in d |
| Buscar valor | 443 in d.values() |
| Claves | d.keys() |
| Valores | d.values() |
| Pares | d.items() |
| Eliminar y devolver | d.pop("puerto") |
| Eliminar | del d["puerto"] |
| Vaciar | d.clear() |
| Cantidad | len(d) |

```python
servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
for clave, valor in servidor.items():
    print(f"{clave} => {valor}")
```

get evita KeyError si falta una clave. keys, values e items son vistas dinámicas. update modifica el diccionario y devuelve None. Los métodos de eliminación son ampliación práctica.

### Ejercicios E05
1. [Crear diccionario](04-diccionarios/ejercicios/E05_ejercicio1.py)
2. [Consultar elementos](04-diccionarios/ejercicios/E05_ejercicio2.py)
3. [Modificar y añadir](04-diccionarios/ejercicios/E05_ejercicio3.py)
4. [Buscar clave](04-diccionarios/ejercicios/E05_ejercicio4.py)
5. [Recorrer pares](04-diccionarios/ejercicios/E05_ejercicio5.py)
6. [Utilizar get](04-diccionarios/ejercicios/E05_ejercicio6.py)

[Ejemplos](04-diccionarios/ejemplos/01_diccionarios.py) · [Reto inventario](04-diccionarios/ejercicios-extra/01_inventario.py) · [Autoevaluación](04-diccionarios/repaso.md)

La teoría completa está en teoria/teoria.py: los bloques están desactivados para probarlos independientemente.



<a id="resumen-7"></a>

## Resumen 7 · 05-funciones-I

## 06 · Funciones I: módulos y funciones existentes
[Índice general](#índice) · [Teoría completa](05-funciones-I/teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/04_intro_python_funciones_I/)

El primer bloque de funciones trata el uso de módulos y las funciones de la biblioteca estándar. La creación de funciones propias con def y return corresponde a Funciones II.

| Función | Argumentos | Resultado |
|---|---|---|
| os.getcwd() | Ninguno | str: directorio de trabajo |
| os.mkdir(path) | Ruta obligatoria | None si crea; excepción si falla |
| os.listdir(path) | Ruta opcional | list de nombres |
| os.rename(src,dst) | Dos rutas obligatorias | None si renombra; excepción si falla |
| os.path.join(a,b) | Componentes | str: ruta construida (ampliación) |

```python
import os
directorio = os.getcwd()
for nombre in os.listdir(directorio):
    print(nombre)
```

Por posición: os.rename(origen, destino). Por nombre: os.rename(dst=destino, src=origen). No ejecutar ambos sobre el mismo origen sin restaurarlo. Practica únicamente con archivos propios.

### Ejercicios E06
1. [Directorio actual](05-funciones-I/ejercicios/E06_ejercicio1.py)
2. [Contenido de /tmp](05-funciones-I/ejercicios/E06_ejercicio2.py)
3. [Crear directorio](05-funciones-I/ejercicios/E06_ejercicio3.py)
4. [Renombrar informe](05-funciones-I/ejercicios/E06_ejercicio4.py)

[Ejemplo completo seguro](05-funciones-I/ejemplos/01_modulo_os.py) · [Reto inventario](05-funciones-I/ejercicios-extra/01_inventario_directorio.py) · [Test resuelto](05-funciones-I/repaso.md)

Los ejercicios conservan las rutas Linux del enunciado. El ejemplo completo utiliza una carpeta temporal privada y puede repetirse. Los métodos os.path y tempfile se incorporan como ampliación.



<a id="resumen-8"></a>

## Resumen 8 · 06-funciones-II

## 07 · Funciones II: funciones propias
[Índice general](#índice) · [Teoría completa](06-funciones-II/teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/05_intro_python_funciones_II/) · [E07](https://angoies.github.io/zonaPython/Bl.01/ejercicios/07_ejercicios_funciones/)

```python
def sumar(a, b=0):
    return a + b

resultado = sumar(10, 5)
print(resultado)  # 15
```

| Concepto | Uso |
|---|---|
| def | Definir función |
| nombre() | Invocar |
| Parámetro | Nombre que recibe información |
| Argumento | Valor concreto enviado |
| return | Devuelve valor y termina la llamada |
| Sin return | Devuelve None |
| b=0 | Valor por defecto |
| f(b=5,a=10) | Argumentos con nombre |
| from utiles import media | Importar función propia |

### Ejercicios E07
Los tres primeros están numerados en el temario; los siete restantes se numeran aquí siguiendo su orden.
1. [Información de servidor](06-funciones-II/ejercicios/E07_ejercicio1.py)
2. [Estado Up/Down](06-funciones-II/ejercicios/E07_ejercicio2.py)
3. [Validar puerto](06-funciones-II/ejercicios/E07_ejercicio3.py)
4. [Validar número 1-10](06-funciones-II/ejercicios/E07_ejercicio4.py)
5. [Solicitar número válido](06-funciones-II/ejercicios/E07_ejercicio5.py)
6. [Validar contraseña ficticia](06-funciones-II/ejercicios/E07_ejercicio6.py)
7. [Comprobar IP bloqueada](06-funciones-II/ejercicios/E07_ejercicio7.py)
8. [Convertir lista de puertos](06-funciones-II/ejercicios/E07_ejercicio8.py)
9. [Mostrar servicios](06-funciones-II/ejercicios/E07_ejercicio9.py)
10. [Mostrar servicios y puertos](06-funciones-II/ejercicios/E07_ejercicio10.py)

[Ejemplos de funciones](06-funciones-II/ejemplos/01_funciones.py) · [Módulos propios: main.py](06-funciones-II/ejemplos/02_modulos_propios/main.py) y [utiles.py](06-funciones-II/ejemplos/02_modulos_propios/utiles.py) · [Monitor ASIR](06-funciones-II/ejercicios-extra/01_monitor_funciones.py) · [Test resuelto](06-funciones-II/repaso.md)

La teoría sigue el temario, con ampliaciones de alcance local y validación. En E07.7 se corrige la IP con comas a la notación habitual con puntos.



<a id="resumen-9"></a>

## Resumen 9 · repaso

## Repaso general
[Índice](#índice)

Preguntas nuevas de práctica, no copia literal de los tests del chat.

1. Si input recibe 10 y 5 y sumas los textos, ¿qué sale?
2. ¿Cómo leer un decimal?
3. ¿Qué devuelve bool("False")?
4. ¿Qué diferencia hay entre = y ==?
5. ¿Cuánto es 10 % 3?
6. ¿Qué devuelve True and False? ¿Y True or False?
7. ¿Qué pasa con un print fuera de un if?
8. ¿Qué valores genera range(1,5)?
9. ¿Dónde inicializar un acumulador?
10. ¿Qué diferencia hay entre break y continue?
11. ¿Cómo calcular una media sin dividir entre cero?
12. ¿Qué devuelve "SRV01"[::-1]?

<details>
<summary>Soluciones</summary>

1. "105": concatenación.
2. float(input("Dato: ")).
3. True: texto no vacío.
4. Asignación frente a comparación.
5. 1: resto.
6. False y True, respectivamente.
7. Se ejecuta independientemente de la condición.
8. 1,2,3,4.
9. Antes del bucle.
10. break sale; continue salta la vuelta.
11. Comprobar cantidad > 0, luego suma/cantidad.
12. "10VRS".

</details>

[Test de listas](03-listas/repaso.md) · [Simulacro integrado](repaso/simulacro.py)

