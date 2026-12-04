# Test — Funciones I y módulos
[Volver al tema](../README.md)

| Nº | Pregunta | A | B | C |
|---|---|---|---|---|
| 1 | ¿Cómo se importa os? | import os | os.import() | import(os) |
| 2 | ¿Qué devuelve os.getcwd()? | Lista | Cadena con ruta | Booleano |
| 3 | ¿Qué comando Linux equivale a getcwd()? | ls | mv | pwd |
| 4 | ¿Qué crea un directorio? | os.mkdir() con ruta | os.listdir() | os.rename() |
| 5 | ¿Qué devuelve mkdir si funciona? | True | 0 | None |
| 6 | ¿Qué devuelve listdir? | Lista de nombres | Diccionario | Cadena |
| 7 | ¿Es obligatorio path en listdir? | Sí | No | Solo en Linux |
| 8 | ¿Qué significa src en rename? | Destino | Origen | Tamaño |
| 9 | ¿Qué sucede si mkdir intenta crear una carpeta existente? | La vacía | Devuelve False | FileExistsError |
| 10 | ¿Qué error produce olvidar import os? | NameError | KeyError | IndexError |
| 11 | ¿Qué forma usa argumentos con nombre? | os.rename(a,b) | os.rename(src=a,dst=b) | os.rename() |
| 12 | ¿Qué hace os.path.join()? | Borra rutas | Crea carpetas | Construye una ruta |

<details>
<summary>Soluciones</summary>

1A — import incorpora el módulo al espacio de nombres.
2B — getcwd devuelve str.
3C — pwd muestra el directorio de trabajo.
4A — mkdir requiere un path.
5C — None indica que terminó sin excepción.
6A — lista de nombres de entradas.
7B — sin path usa el directorio actual.
8B — source significa origen.
9C — si ya existe, se produce FileExistsError.
10A — os no está definido.
11B — se indican nombres de parámetros.
12C — join construye la ruta, no crea carpetas.

</details>
