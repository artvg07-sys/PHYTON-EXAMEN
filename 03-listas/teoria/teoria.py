# -*- coding: utf-8 -*-
# APUNTES DE ESTUDIO — ejemplos independientes.
# Cada bloque Python está protegido por if False para evitar ejecutar todos
# los ejemplos a la vez (algunos piden datos o ilustran errores).
# Para probar uno, copia solo su código indentado a otro .py, quitando
# los cuatro espacios iniciales comunes, o cambia su if False a if True.
# Los ejemplos que dependen de los anteriores deben probarse juntos.

# # Tema 4 · Listas en Python — teoría desarrollada

# [Volver al tema](../README.md) · [Índice general](../../README.md) · [Ejercicios E04](../ejercicios/) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_listas/)

# Las listas combinan lo que hemos visto de variables, cadenas, conversiones, condiciones y bucles. En ASIR nos permiten guardar usuarios, nombres de servidores, puertos, direcciones IP y resultados de monitorización.

# ## Índice

# - [1. Qué es una lista](#1-qué-es-una-lista)
# - [2. Acceder a los elementos](#2-acceder-a-los-elementos)
# - [3. Slicing](#3-slicing)
# - [4. Modificar elementos](#4-modificar-elementos)
# - [5. Comprobar si una lista está vacía](#5-comprobar-si-una-lista-está-vacía)
# - [6. Recorrer listas con bucles](#6-recorrer-listas-con-bucles)
# - [7. Buscar elementos](#7-buscar-elementos)
# - [8. Añadir, eliminar y ordenar](#8-añadir-eliminar-y-ordenar)
# - [9. Convertir cadenas en listas con split](#9-convertir-cadenas-en-listas-con-split)
# - [10. Calcular la media de una lista](#10-calcular-la-media-de-una-lista)
# - [11. Comprensión de listas](#11-comprensión-de-listas)
# - [12. Resumen para examen](#12-resumen-para-examen)
# - [13. Ejercicios E04](#13-ejercicios-e04)
# - [14. Reto de ASIR](#14-reto-de-asir)

# ## 1. Qué es una lista

# Hasta ahora, para guardar cuatro puertos podíamos crear cuatro variables:

if False:  # Ejemplo independiente; activar solo para probarlo.
    puerto1 = 22
    puerto2 = 80
    puerto3 = 443
    puerto4 = 8080


# Si tuviéramos 100 puertos, necesitaríamos 100 variables. Una lista permite guardar todos los valores en una sola estructura.

if False:  # Ejemplo independiente; activar solo para probarlo.
    # Los corchetes indican una lista; las comas separan elementos.
    puertos = [22, 80, 443, 8080]

    print(puertos)
    print(type(puertos))


# Resultado:

# Resultado esperado:
# [22, 80, 443, 8080]
# <class 'list'>


# Una lista conserva el orden, permite valores repetidos y puede contener diferentes tipos. Es preferible usar valores del mismo tipo cuando vas a realizar operaciones con ellos.

if False:  # Ejemplo independiente; activar solo para probarlo.
    # Lista de números enteros.
    puertos = [22, 80, 443]

    # Lista de cadenas.
    servidores = ["SRV01", "SRV02", "FW01"]

    # Lista de decimales.
    temperaturas = [35.5, 40.2, 65.8]

    # Lista vacía: podremos añadir elementos después.
    usuarios = []

    # Ejemplo de lista con distintos tipos.
    datos = ["SRV01", 22, True]


# ## 2. Acceder a los elementos

# Igual que con las cadenas, podemos acceder a una posición concreta. Python empieza a contar desde 0.

# Para puertos = [22, 80, 443, 8080]:

# | Índice positivo | 0 | 1 | 2 | 3 |
# |---|---|---|---|---|
# | Valor | 22 | 80 | 443 | 8080 |
# | Índice negativo | -4 | -3 | -2 | -1 |

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 443, 8080]

    print(puertos[0])  # Primer elemento.
    print(puertos[1])  # Segundo elemento.
    print(puertos[-1])  # Último elemento.
    print(len(puertos))  # Cantidad de elementos.


# Resultado:

# Resultado esperado:
# 22
# 80
# 8080
# 4


# La última posición positiva es len(puertos)-1. Las dos siguientes instrucciones son equivalentes si la lista no está vacía:

if False:  # Ejemplo independiente; activar solo para probarlo.
    print(puertos[len(puertos) - 1])  # 8080
    print(puertos[-1])  # 8080


# **Error frecuente:** puertos[4] genera IndexError, porque solo existen índices positivos de 0 a 3. Si la lista está vacía, tampoco podemos acceder a [0] o [-1].

# ## 3. Slicing

# El slicing permite obtener parte de una lista. Su sintaxis es lista[inicio:fin:paso]. El inicio se incluye y el final se excluye.

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 443, 8080, 3306]

    print(puertos[1:4])  # Índices 1, 2 y 3.
    print(puertos[:3])  # Desde el inicio hasta antes de 3.
    print(puertos[2:])  # Desde 2 hasta el final.
    print(puertos[::-1])  # Copia invertida.


# | Instrucción | Resultado |
# |---|---|
# | puertos[1:4] | [80, 443, 8080] |
# | puertos[:3] | [22, 80, 443] |
# | puertos[2:] | [443, 8080, 3306] |
# | puertos[::-1] | [3306, 8080, 443, 80, 22] |

# También podemos guardar el fragmento:

if False:  # Ejemplo independiente; activar solo para probarlo.
    nueva_lista = puertos[1:4]
    print(nueva_lista)  # [80, 443, 8080]
    print(puertos)  # La lista original conserva sus cinco elementos.


# El paso es opcional; por defecto es 1. Con puertos[::2] obtenemos [22, 443, 3306]. Con paso -1 recorremos al revés.

# ## 4. Modificar elementos

# Las listas son mutables. Esto significa que podemos modificar directamente los valores de sus posiciones, a diferencia de las cadenas.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidores = ["SRV01", "SRV02", "FW01"]

    # Sustituimos el valor del índice 0.
    servidores[0] = "WEB01"
    print(servidores)


# Resultado:

# Resultado esperado:
# ['WEB01', 'SRV02', 'FW01']


# No aumenta el tamaño: hemos reemplazado un elemento, no añadido otro.

# | Característica | Cadenas | Listas |
# |---|---|---|
# | Índices | Sí | Sí |
# | Slicing | Sí | Sí |
# | len() | Sí | Sí |
# | Modificación directa por índice | No | Sí |
# | Tipo | str | list |

# Una consecuencia de la mutabilidad (ampliación útil): otra = servidores no hace una copia independiente, sino que ambas variables hacen referencia a la misma lista. Para una copia superficial de una lista de valores simples, usa otra = servidores[:] o servidores.copy().

# ## 5. Comprobar si una lista está vacía

# Primera forma: comprobar la longitud.

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = []

    if len(usuarios) == 0:
        print("Lista vacía")
    else:
        print("Hay usuarios registrados")


# Forma recomendada:

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = []

    # Una lista vacía se evalúa como False.
    if usuarios:
        print("Hay usuarios registrados")
    else:
        print("Lista vacía")


# Las dos formas producen Lista vacía. También puedes utilizar if not usuarios: para comprobar directamente que está vacía.

# | Expresión | Resultado |
# |---|---|
# | bool([]) | False |
# | bool([22, 80]) | True |
# | bool([0]) | True |
# | bool([""]) | True |

# Lo importante es si la lista contiene elementos, no si los elementos individualmente son verdaderos o falsos.

# Ejemplo para acceder al último elemento con seguridad:

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = []
    if usuarios:
        print(usuarios[-1])
    else:
        print("No hay usuarios")


# ## 6. Recorrer listas con bucles

# ### 6.1. Recorrer directamente los valores

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidores = ["SRV01", "SRV02", "FW01"]

    for servidor in servidores:
        # En cada vuelta, servidor recibe el siguiente nombre.
        print(f"Comprobando {servidor}")


# Resultado:

# Resultado esperado:
# Comprobando SRV01
# Comprobando SRV02
# Comprobando FW01


# | Vuelta | servidor |
# |---|---|
# | 1 | SRV01 |
# | 2 | SRV02 |
# | 3 | FW01 |

# No necesitamos range si solo queremos los valores.

# ### 6.2. Recorrer índices y valores

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidores = ["SRV01", "SRV02", "FW01"]

    for i in range(len(servidores)):
        print(f"Posición {i}: {servidores[i]}")


# Resultado:

# Resultado esperado:
# Posición 0: SRV01
# Posición 1: SRV02
# Posición 2: FW01


# | Instrucción | Función |
# |---|---|
# | len(servidores) | Devuelve 3 |
# | range(3) | Genera 0, 1, 2 |
# | servidores[i] | Obtiene el elemento de la posición i |

# Utiliza for valor in lista si solo necesitas los valores, y range(len(lista)) cuando necesitas la posición. Si escribes print(i), solo salen índices, no nombres.

# ### 6.3. Contar elementos que cumplen una condición

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = [45, 85, 95]
    alertas = 0

    for valor in cpu:
        if valor >= 80:
            alertas += 1

    print(alertas)  # 2


# Combinamos el for del tema anterior, un contador y una condición. El contador está fuera del bucle para que no se reinicie.

# ## 7. Buscar elementos

# ### 7.1. Operador in

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 443]
    puerto = int(input("Introduce un puerto: "))

    if puerto in puertos:
        print("Puerto encontrado")
    else:
        print("Puerto no encontrado")


# Si introducimos 80, aparece Puerto encontrado. Si introducimos 53, aparece Puerto no encontrado.

# ¿Por qué convertimos con int()? Porque los elementos son enteros e input devuelve str.

if False:  # Ejemplo independiente; activar solo para probarlo.
    print(22 in puertos)  # True
    print("22" in puertos)  # False
    print(53 not in puertos)  # True


# En una lista in comprueba la pertenencia de un elemento, no si un fragmento de texto aparece dentro de uno de los elementos.

# ### 7.2. index(): conocer la posición

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 443]
    print(puertos.index(443))  # 2


# Si hay valores repetidos, devuelve la primera posición. Si no encuentra el elemento, genera ValueError; no devuelve -1.

# Forma segura para el nivel actual:

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 443]
    puerto = int(input("Puerto a buscar: "))

    if puerto in puertos:
        posicion = puertos.index(puerto)
        print(f"Encontrado en la posición {posicion}")
    else:
        print("El puerto no existe")


# Prueba: 443 -> posición 2; 53 -> El puerto no existe.

# ### 7.3. Alternativa con try/except (adelanto)

# El temario presenta otra forma de evitar que el programa se detenga cuando index no encuentra un elemento:

if False:  # Ejemplo independiente; activar solo para probarlo.
    ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]
    ip = input("IP a buscar: ")

    try:
        # Intentamos obtener la posición.
        posicion = ips.index(ip)
        print(f"IP encontrada en la posición {posicion}")
    except ValueError:
        # Solo se ejecuta si se produce ese tipo de error.
        print("IP no encontrada")


# Estudiaremos las excepciones con detalle más adelante. Por ahora recomiendo comprobar con in antes de index.

# ### 7.4. count(): contar apariciones (ampliación)

if False:  # Ejemplo independiente; activar solo para probarlo.
    puertos = [22, 80, 22, 443]
    print(puertos.count(22))  # 2
    print(puertos.count(53))  # 0


# No confundir index (posición) con count (cantidad de apariciones) ni len (cantidad total).

# ## 8. Añadir, eliminar y ordenar

# Este apartado es especialmente importante para el examen: selecciona el método según lo que pida el enunciado.

# ### 8.1. append(): añadir al final

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis"]

    # Añadimos carlos después de todos los elementos existentes.
    usuarios.append("carlos")
    print(usuarios)


# Resultado:

# Resultado esperado:
# ['ana', 'luis', 'carlos']


# append será útil para guardar datos introducidos en un bucle.

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = []
    for i in range(3):
        nombre = input("Usuario: ")
        usuarios.append(nombre)  # Conserva cada nombre introducido.
    print(usuarios)


# Con ana, luis y marta obtenemos ['ana', 'luis', 'marta'].

# ### 8.2. insert(): añadir en una posición concreta

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis", "marta"]

    # Primer argumento: posición. Segundo: nuevo valor.
    usuarios.insert(1, "carlos")
    print(usuarios)


# Resultado:

# Resultado esperado:
# ['ana', 'carlos', 'luis', 'marta']


# Luis no desaparece: se desplaza a la posición 2. La lista aumenta de tamaño. No confundas insert(1,"carlos") con usuarios[1] = "carlos", que reemplazaría a Luis.

# ### 8.3. pop(): eliminar por posición

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis", "marta"]

    # pop sin argumento elimina el último y lo devuelve.
    eliminado = usuarios.pop()
    print(usuarios)
    print("Eliminado:", eliminado)


# Resultado:

# Resultado esperado:
# ['ana', 'luis']
# Eliminado: marta


# También podemos eliminar el primero o indicar otra posición:

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis", "marta"]
    eliminado = usuarios.pop(0)
    print(eliminado)  # ana
    print(usuarios)  # ['luis', 'marta']


# pop devuelve el valor que elimina, además de modificar la lista. Si la lista está vacía o la posición no existe, genera IndexError.

# ### 8.4. remove(): eliminar por valor (ampliación)

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis", "marta"]
    usuarios.remove("luis")
    print(usuarios)  # ['ana', 'marta']


# remove elimina la primera aparición del valor indicado. Si el valor no está, genera ValueError. Para evitarlo:

if False:  # Ejemplo independiente; activar solo para probarlo.
    if "luis" in usuarios:
        usuarios.remove("luis")


# ### 8.5. clear(): vaciar una lista

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = ["ana", "luis", "marta"]
    usuarios.clear()
    print(usuarios)  # []


# Conservamos la lista, pero eliminamos todos sus elementos.

# | Instrucción | Qué elimina |
# |---|---|
# | usuarios.pop() | Último elemento |
# | usuarios.pop(1) | Elemento del índice 1 |
# | usuarios.remove("luis") | Primera aparición de Luis |
# | usuarios.clear() | Todos los elementos |

# ### 8.6. sort(): ordenar

if False:  # Ejemplo independiente; activar solo para probarlo.
    edades = [34, 18, 55, 21, 40]

    # Orden ascendente: de menor a mayor.
    edades.sort()
    print(edades)


# Resultado:

# Resultado esperado:
# [18, 21, 34, 40, 55]


# Orden descendente:

if False:  # Ejemplo independiente; activar solo para probarlo.
    edades.sort(reverse=True)
    print(edades)  # [55, 40, 34, 21, 18]


# sort modifica la lista directamente y devuelve None. No escribas edades = edades.sort(): perderías la referencia guardada en edades y tendrías None.

# Si necesitas conservar la original, sorted() devuelve una lista nueva:

if False:  # Ejemplo independiente; activar solo para probarlo.
    edades = [34, 18, 55]
    ordenadas = sorted(edades)
    print(edades)  # [34, 18, 55]
    print(ordenadas)  # [18, 34, 55]


# sorted es una ampliación útil. Para ordenar números correctamente, deben ser números, no cadenas; ["2","10"] se ordena lexicográficamente como ["10","2"].

# ### 8.7. reverse(): invertir el orden actual

if False:  # Ejemplo independiente; activar solo para probarlo.
    numeros = [5, 2, 8]
    numeros.reverse()
    print(numeros)


# Resultado:

# Resultado esperado:
# [8, 2, 5]


# reverse no ordena: únicamente invierte el orden existente. Para obtener orden descendente puedes ordenar primero y después invertir:

if False:  # Ejemplo independiente; activar solo para probarlo.
    edades = [34, 18, 55, 21, 40]
    edades.sort()
    print(edades)  # [18, 21, 34, 40, 55]
    edades.reverse()
    print(edades)  # [55, 40, 34, 21, 18]


# Diferencia esencial respecto a las cadenas: los métodos append, insert, remove, clear, sort y reverse modifican la lista y devuelven None. pop devuelve el valor eliminado. Los métodos de texto lower y replace generan un nuevo texto.

# ## 9. Convertir cadenas en listas con split

# Si tenemos varios usuarios separados por dos puntos:

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuarios = "ana:luis:marta"

    # Dividimos donde aparece el separador indicado.
    lista = usuarios.split(":")
    print(lista)
    print(type(lista))


# Resultado:

# Resultado esperado:
# ['ana', 'luis', 'marta']
# <class 'list'>


# | Expresión | Resultado |
# |---|---|
# | "ana,luis,marta".split(",") | ["ana","luis","marta"] |
# | "10;20;30".split(";") | ["10","20","30"] |
# | "Hola Mundo".split() | ["Hola","Mundo"] |

# split sin argumento separa por espacios en blanco. Con un separador explícito, dos separadores consecutivos producen un elemento vacío.

# ### 9.1. Solicitar varios usuarios con input()

if False:  # Ejemplo independiente; activar solo para probarlo.
    texto = input("Introduce usuarios separados por comas: ")
    usuarios = texto.split(",")

    for usuario in usuarios:
        print(usuario.strip())  # Elimina espacios de los extremos.


# Ejemplo de ejecución:

# Resultado esperado:
# Introduce usuarios separados por comas: ana, luis, marta
# ana
# luis
# marta


# strip se añade como ampliación para manejar espacios tras las comas. No modifica la lista original en este ejemplo; solo se imprime el texto limpio.

# ### 9.2. Los elementos siguen siendo cadenas

if False:  # Ejemplo independiente; activar solo para probarlo.
    numeros = "10;20;30"
    lista = numeros.split(";")
    print(lista)  # ['10', '20', '30']
    print(type(lista[0]))  # <class 'str'>


# split transforma una cadena en una lista de cadenas. No convierte los elementos a int o float. Para calcular sumas o medias, convierte cada elemento.

# ## 10. Calcular la media de una lista

# Este ejercicio combina input(), split(), for, float(), acumuladores y len(). Es uno de los ejemplos más útiles de cara al examen.

if False:  # Ejemplo independiente; activar solo para probarlo.
    lectura = input("Introduce las notas separadas por ;: ")

    # Convertimos la entrada en una lista de cadenas.
    notas = lectura.split(";")

    # Inicializamos un acumulador antes del bucle.
    suma = 0

    # Recorremos cada nota.
    for nota in notas:
        # Convertimos la cadena a decimal antes de sumar.
        suma += float(nota)

    # Dividimos el total entre el número de notas.
    media = suma / len(notas)
    print(f"Media: {media:.2f}")


# Si introducimos 5;7;8;10, notas contiene ["5","7","8","10"].

# | Iteración | Nota | Operación | Acumulador |
# |---|---|---|---|
# | Inicial | — | suma = 0 | 0 |
# | 1 | "5" | 0 + 5.0 | 5.0 |
# | 2 | "7" | 5.0 + 7.0 | 12.0 |
# | 3 | "8" | 12.0 + 8.0 | 20.0 |
# | 4 | "10" | 20.0 + 10.0 | 30.0 |

# Finalmente, media = 30 / 4 = 7.5.

# Salida:

# Resultado esperado:
# Media: 7.50


# Este ejemplo presupone al menos una nota numérica y ningún fragmento vacío. Si escribes 5;;8, se genera un elemento vacío y float("") produce ValueError. Una cadena vacía con split(";") devuelve [""] y no una lista vacía.

# ### 10.1. Alternativa cuando ya tenemos una lista numérica

if False:  # Ejemplo independiente; activar solo para probarlo.
    notas = [5, 7, 8, 10]

    if notas:  # Evitar dividir entre cero.
        media = sum(notas) / len(notas)
        print(f"Media: {media:.2f}")
        print("Nota máxima:", max(notas))
        print("Nota mínima:", min(notas))
    else:
        print("No hay notas")


# Resultado:

# Resultado esperado:
# Media: 7.50
# Nota máxima: 10
# Nota mínima: 5


# sum, min y max son ampliaciones para resolver ejercicios de forma práctica. Si el enunciado exige un acumulador, utiliza el for tradicional. min y max sobre una lista vacía generan ValueError.

# ## 11. Comprensión de listas

# Este apartado puede parecer complicado inicialmente, pero simplemente es una manera abreviada de crear una lista mediante un bucle.

# ### Forma tradicional

if False:  # Ejemplo independiente; activar solo para probarlo.
    numeros = ["10", "20", "30", "40"]

    # Creamos una lista vacía donde guardaremos números enteros.
    enteros = []

    # Recorremos los textos uno a uno.
    for numero in numeros:
        # Convertimos cada texto a int y lo añadimos al final.
        enteros.append(int(numero))

    print(enteros)


# ### Forma abreviada

if False:  # Ejemplo independiente; activar solo para probarlo.
    numeros = ["10", "20", "30", "40"]

    # Para cada numero de numeros, guardamos int(numero) en la nueva lista.
    enteros = [int(numero) for numero in numeros]

    print(enteros)


# Ambos programas producen:

# Resultado esperado:
# [10, 20, 30, 40]


# La estructura general es:

if False:  # Ejemplo independiente; activar solo para probarlo.
    [expresion for elemento in lista]


# ### Entenderla paso a paso

# Primero identificamos la parte for numero in numeros: recorre los elementos de la lista original. Después, int(numero) es la expresión que se evalúa para cada elemento. Finalmente, los corchetes construyen una nueva lista con los resultados.

# | Vuelta | numero (str) | int(numero) | enteros |
# |---|---|---|---|
# | Inicial | — | — | [] |
# | 1 | "10" | 10 | [10] |
# | 2 | "20" | 20 | [10, 20] |
# | 3 | "30" | 30 | [10, 20, 30] |
# | 4 | "40" | 40 | [10, 20, 30, 40] |

# Podemos comprobar que el tipo ha cambiado:

if False:  # Ejemplo independiente; activar solo para probarlo.
    print(type(numeros[0]))  # <class 'str'>
    print(type(enteros[0]))  # <class 'int'>


# La lista original sigue teniendo textos; enteros es otra lista.

# ### Otro ejemplo: calcular dobles

if False:  # Ejemplo independiente; activar solo para probarlo.
    numeros = [1, 2, 3, 4, 5]
    dobles = [numero * 2 for numero in numeros]
    print(dobles)


# Resultado:

# Resultado esperado:
# [2, 4, 6, 8, 10]


# Equivale a:

if False:  # Ejemplo independiente; activar solo para probarlo.
    dobles = []
    for numero in numeros:
        dobles.append(numero * 2)


# ### Aplicación a notas separadas por punto y coma

if False:  # Ejemplo independiente; activar solo para probarlo.
    lectura = input("Notas separadas por ;: ")
    notas = [float(nota) for nota in lectura.split(";")]
    print(notas)
    print(f"Media: {sum(notas) / len(notas):.2f}")


# Con 5;7;8;10 obtenemos [5.0, 7.0, 8.0, 10.0] y Media: 7.50. Se presupone entrada válida.

# Aunque una comprensión como [print(x) for x in lista] puede ejecutarse, genera una lista de valores None innecesaria. Para imprimir elementos, utiliza un for normal. Para crear una nueva lista, utiliza una comprensión si te resulta clara.

# Recomendación de estudio: domina primero for y append. Después practica la forma abreviada. Ambas son válidas si el ejercicio no exige una sintaxis concreta.

# ## 12. Resumen para examen

# | Instrucción | Utilidad |
# |---|---|
# | lista = [] | Crear lista vacía |
# | lista[0] | Primer elemento |
# | lista[-1] | Último elemento |
# | len(lista) | Cantidad de elementos |
# | lista[1:3] | Obtener índices 1 y 2 |
# | lista[0] = valor | Sustituir un elemento |
# | lista.append(valor) | Añadir al final |
# | lista.insert(i, valor) | Insertar en una posición |
# | lista.pop() | Quitar y devolver último |
# | lista.pop(i) | Quitar y devolver por posición |
# | lista.remove(valor) | Quitar primera coincidencia |
# | lista.clear() | Vaciar |
# | lista.sort() | Orden ascendente |
# | lista.sort(reverse=True) | Orden descendente |
# | lista.reverse() | Invertir orden actual |
# | lista.index(valor) | Buscar primera posición |
# | lista.count(valor) | Contar apariciones |
# | valor in lista | Comprobar pertenencia |
# | texto.split(";") | Convertir texto en lista de cadenas |
# | [int(x) for x in lista] | Crear lista de enteros |
# | sum(lista) | Sumar valores numéricos |
# | max(lista) / min(lista) | Mayor / menor |

# ### Fallos que debes evitar

# - Contar índices desde 1.
# - Confundir el último índice con len(lista).
# - Usar index sin comprobar la existencia del valor.
# - Escribir lista = lista.sort() o lista = lista.append(valor).
# - Confundir reverse con ordenar de mayor a menor.
# - Sumar directamente los textos obtenidos mediante split.
# - Inicializar el acumulador dentro del bucle.
# - Dividir entre cero cuando la lista numérica está vacía.

# ## 13. Ejercicios E04

# Los archivos contienen enunciado resumido, código explicado mediante comentarios # y datos de prueba. Usa la teoría anterior para entender por qué cada solución funciona.

# | Ejercicio | Objetivo | Método principal | Prueba clave |
# |---|---|---|---|
# | [1](../ejercicios/E04_ejercicio1.py) | Consultar puertos | índices y len | 22, 8080, 5 |
# | [2](../ejercicios/E04_ejercicio2.py) | Modificar usuarios | asignación, append, insert | alfredo, carlos, luis, marta, raquel |
# | [3](../ejercicios/E04_ejercicio3.py) | Buscar IP | in | 10.0.0.1 encontrada |
# | [4](../ejercicios/E04_ejercicio4.py) | Posición de IP | in e index | posición 1 |
# | [5](../ejercicios/E04_ejercicio5.py) | Ordenar edades | sort y reverse | ascendente y descendente |
# | [6](../ejercicios/E04_ejercicio6.py) | Separar usuarios | split y for | un usuario por línea |
# | [7](../ejercicios/E04_ejercicio7.py) | Media de notas | float y acumulador | 5;7;8;10 -> 7.50 |
# | [8](../ejercicios/E04_ejercicio8.py) | Convertir cadenas a enteros | comprensión | [10,20,30,40] |

# ## 14. Reto de ASIR

# Objetivo: solicitar la cantidad de servidores, leer cada porcentaje de CPU, guardar todos en una lista y mostrar número de alertas, media, mínimo y máximo.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cantidad = int(input("Cantidad de servidores: "))
    cpu = []

    if cantidad <= 0:
        print("Cantidad incorrecta")
    else:
        # Primer bucle: recogemos y guardamos los datos.
        for i in range(1, cantidad + 1):
            valor = float(input(f"CPU de SRV{i} (%): "))

            # Validamos que esté dentro del intervalo.
            while valor < 0 or valor > 100:
                valor = float(input("CPU entre 0 y 100: "))

            cpu.append(valor)

        # Segundo bucle: procesamos la información almacenada.
        alertas = 0
        suma = 0
        for valor in cpu:
            suma += valor
            if valor >= 80:
                alertas += 1

        print("Valores registrados:", cpu)
        print("Alertas:", alertas)
        print(f"Media: {suma / len(cpu):.2f}%")
        print("Mínimo:", min(cpu))
        print("Máximo:", max(cpu))


# Prueba con tres servidores: 45, 85 y 95.

# | Vuelta | CPU | Lista al guardar |
# |---|---|---|
# | 1 | 45 | [45.0] |
# | 2 | 85 | [45.0, 85.0] |
# | 3 | 95 | [45.0, 85.0, 95.0] |

# Resultado:

# Resultado esperado:
# Valores registrados: [45.0, 85.0, 95.0]
# Alertas: 2
# Media: 75.00%
# Mínimo: 45.0
# Máximo: 95.0


# ¿Por qué usar una lista si antes conseguíamos la media con un acumulador? Porque ahora conservamos todos los datos y podemos volver a recorrerlos, buscar valores, ordenarlos y obtener estadísticas adicionales. Los datos se introducen a mano: es una simulación.

# [Solución ejecutable](../ejercicios-extra/01_monitor_lista.py) · [Autoevaluación](../repaso.md)

# ---

# Siguiente tema: diccionarios. Las listas guardan elementos por posición; los diccionarios permitirán asociar datos mediante claves.

