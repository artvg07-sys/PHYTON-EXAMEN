# -*- coding: utf-8 -*-
# APUNTES DE ESTUDIO — ejemplos independientes.
# Cada bloque Python está protegido por if False para evitar ejecutar todos
# los ejemplos a la vez (algunos piden datos o ilustran errores).
# Para probar uno, copia solo su código indentado a otro .py, quitando
# los cuatro espacios iniciales comunes, o cambia su if False a if True.
# Los ejemplos que dependen de los anteriores deben probarse juntos.

# # Tema 3 · Bucles — teoría desarrollada

# [Volver al tema](../README.md) · [Índice general](../../../README.md) · [Ejercicios E03](../ejercicios/)

# Hasta ahora hemos ejecutado instrucciones una vez o según una condición. Un bucle repite un bloque automáticamente. Cada vuelta recibe el nombre de iteración.

# | Bucle | Uso habitual |
# |---|---|
# | for | Recorrer una secuencia o repetir un número conocido de veces |
# | while | Repetir mientras una condición sea verdadera |

# ## 1. Bucle for

# Sin bucle tendríamos que repetir el mismo print cinco veces. Con for:

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(5):
        print("Comprobando servidor")


# Para entender la variable i:

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(5):
        print(i)


# Salida:

# Resultado esperado:
# 0
# 1
# 2
# 3
# 4


# | Vuelta | i |
# |---|---|
# | 1 | 0 |
# | 2 | 1 |
# | 3 | 2 |
# | 4 | 3 |
# | 5 | 4 |

# Python asigna automáticamente a i el siguiente valor. No necesitamos i += 1. Cuando se agotan los valores, termina.

# ## 2. range(inicio, fin, paso)

# El límite final no está incluido. Inicio por defecto 0; paso por defecto 1.

# | Código | Valores |
# |---|---|
# | range(5) | 0,1,2,3,4 |
# | range(1,6) | 1,2,3,4,5 |
# | range(1,11) | 1 a 10 |
# | range(0,10,2) | 0,2,4,6,8 |
# | range(10,0,-1) | 10,9,8,7,6,5,4,3,2,1 |
# | range(5,1) | Ninguno |

# El paso negativo retrocede; el paso cero no está permitido. Si quieres incluir n, escribe range(1,n+1).

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(1, 6):
        print(f"Comprobando servidor SRV0{i}")


# Salida:

# Resultado esperado:
# Comprobando servidor SRV01
# Comprobando servidor SRV02
# Comprobando servidor SRV03
# Comprobando servidor SRV04
# Comprobando servidor SRV05


# El ejemplo solo muestra mensajes, no comprueba servidores reales.

# ### Contar hacia atrás

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(5, 0, -1):
        print(i)
    print("Fin")


# Salida: 5, 4, 3, 2, 1 y Fin, en líneas diferentes.

# ## 3. print() y el parámetro end

# Por defecto print() termina con un salto de línea.

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(1, 6):
        print(i, end=" ")
    print()  # Añade un salto de línea al terminar el recorrido


# Salida:

# Resultado esperado:
# 1 2 3 4 5


# Con end=" " sustituimos el salto de línea por un espacio.

# ## 4. Contadores y acumuladores

# ### 4.1. Contador

# Un contador almacena cuántas veces ocurre algo.

if False:  # Ejemplo independiente; activar solo para probarlo.
    contador = 0  # Inicializamos antes del bucle
    for i in range(5):
        contador = contador + 1
    print(contador)  # 5


# contador += 1 es equivalente a contador = contador + 1.

# ### 4.2. Acumulador

# Un acumulador conserva resultados parciales, por ejemplo una suma.

if False:  # Ejemplo independiente; activar solo para probarlo.
    suma = 0
    for i in range(1, 6):
        suma = suma + i  # Equivale a suma += i
    print(suma)  # 15


# | Vuelta | i | Operación | suma |
# |---|---|---|---|
# | Inicial | — | — | 0 |
# | 1 | 1 | 0 + 1 | 1 |
# | 2 | 2 | 1 + 2 | 3 |
# | 3 | 3 | 3 + 3 | 6 |
# | 4 | 4 | 6 + 4 | 10 |
# | 5 | 5 | 10 + 5 | 15 |

# ### 4.3. Contar solo los números pares

if False:  # Ejemplo independiente; activar solo para probarlo.
    contador = 0
    for i in range(1, 6):
        if i % 2 == 0:  # Solo si el resto al dividir entre 2 es cero
            contador += 1
    print(contador)  # 2, porque únicamente 2 y 4 son pares


# Contador cuenta sucesos; acumulador suma valores. Se pueden usar ambos a la vez.

# ### 4.4. Error frecuente: reiniciar dentro del bucle

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(1, 6):
        suma = 0
        suma += i
    print(suma)  # 5, no 15


# Cada vuelta borra lo acumulado. Si necesitas el total, inicializa suma = 0 antes del for. Además, imprime fuera del bucle si solo quieres el resultado final.

# ## 5. Bucle while

# while comprueba una condición antes de cada vuelta.

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = 1
    while numero <= 5:
        print(numero)
        numero += 1


# | numero antes de evaluar | Condición | Qué sucede |
# |---|---|---|
# | 1 | True | Imprime 1; pasa a 2 |
# | 2 | True | Imprime 2; pasa a 3 |
# | 3 | True | Imprime 3; pasa a 4 |
# | 4 | True | Imprime 4; pasa a 5 |
# | 5 | True | Imprime 5; pasa a 6 |
# | 6 | False | Termina |

# Salida: 1 a 5, en líneas separadas. A diferencia de for con range, tenemos que actualizar la variable nosotros. Si la condición ya es falsa al principio, no se ejecuta ninguna vuelta.

# ### 5.1. Bucles infinitos

# Ejemplo que no debes ejecutar sin estar preparado para detenerlo:

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = 1
    while numero <= 5:
        print(numero)
        # Falta numero += 1


# Siempre imprime 1 porque numero nunca cambia. Para detener un bucle infinito en la terminal de VS Code, utiliza Ctrl+C.

# ## 6. while con input(): repetir hasta cero

# Cuando desconocemos cuántos datos va a introducir el usuario, utilizamos while.

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = int(input("Introduce un numero: "))

    while numero != 0:
        print(f"Has introducido: {numero}")

        # Pedimos un nuevo número para que la condición pueda cambiar.
        numero = int(input("Introduce otro numero: "))

    print("Fin del programa")


# Ejemplo de ejecución:

# Resultado esperado:
# Introduce un numero: 5
# Has introducido: 5
# Introduce otro numero: 8
# Has introducido: 8
# Introduce otro numero: 0
# Fin del programa


# El cero es un valor centinela: indica que hay que terminar y no se procesa como dato. Solicitamos un número antes del while para poder evaluar la condición, y otro dentro de cada vuelta.

# ## 7. while True y break

# Otra forma de resolver el mismo problema:

if False:  # Ejemplo independiente; activar solo para probarlo.
    while True:
        numero = int(input("Introduce un numero: "))
        if numero == 0:
            break  # Sale del bucle inmediatamente.
        print(f"Has introducido: {numero}")

    print("Fin del programa")


# while True tiene una condición siempre verdadera, pero break permite terminar de forma controlada. Si se escribe 0, no llega al print interior. El print final sí se ejecuta. break solo sale del bucle más cercano, no necesariamente del programa entero.

# ### Menú repetitivo aplicado a ASIR

if False:  # Ejemplo independiente; activar solo para probarlo.
    while True:
        print("\n1. Comprobar servidor")
        print("2. Mostrar usuarios")
        print("3. Salir")
        opcion = int(input("Selecciona una opcion: "))

        match opcion:
            case 1:
                print("Comprobando servidor")
            case 2:
                print("Mostrando usuarios")
            case 3:
                print("Saliendo")
                break
            case _:
                print("Opcion incorrecta")


# Si elegimos 1 o 2, se ejecuta la opción y el menú reaparece. Si elegimos 3, break termina el while. Si se escribe 9, aparece Opcion incorrecta y vuelve al menú. Se presupone entrada entera; también podemos usar input con case de texto.

# [Versión ejecutable](../ejercicios-extra/01_menu.py).

# ## 8. continue: saltar una iteración

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(1, 6):
        if i == 3:
            continue
        print(i)


# Salida:

# Resultado esperado:
# 1
# 2
# 4
# 5


# Al llegar a 3 se salta el print de esa vuelta, pero el bucle continúa con 4 y 5.

# Si usamos break:

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(1, 6):
        if i == 3:
            break
        print(i)


# Salida: 1 y 2.

# | Instrucción | Efecto |
# |---|---|
# | break | Termina todo el bucle actual |
# | continue | Salta el resto de esta iteración |

# En while, cuidado con continue: si salta el incremento de la variable, podría causar un bucle infinito.

# ## 9. Recorrer cadenas

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    for caracter in servidor:
        print(caracter)


# Cada vuelta obtiene directamente un carácter.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    for i in range(len(servidor)):
        print(f"{i}: {servidor[i]}")


# Salida:

# Resultado esperado:
# 0: S
# 1: R
# 2: V
# 3: 0
# 4: 1


# len devuelve 5; range genera 0 a 4; servidor[i] obtiene el carácter de esa posición. Si escribieras print(i), solo obtendrías los índices.

# ## 10. Bucles anidados

if False:  # Ejemplo independiente; activar solo para probarlo.
    for servidor in range(1, 4):
        for disco in range(1, 3):
            print(f"Servidor {servidor} - Disco {disco}")


# Salida:

# Resultado esperado:
# Servidor 1 - Disco 1
# Servidor 1 - Disco 2
# Servidor 2 - Disco 1
# Servidor 2 - Disco 2
# Servidor 3 - Disco 1
# Servidor 3 - Disco 2


# Por cada vuelta exterior se ejecuta todo el bucle interior. En este ejemplo hay 3 * 2 = 6 impresiones.

# ## 11. Ejercicios E03: planteamiento y pruebas

# | Ejercicio | Objetivo | Concepto clave |
# |---|---|---|
# | [1](../ejercicios/E03_ejercicio1.py) | Contar 0 a 9 | range(10) |
# | [2](../ejercicios/E03_ejercicio2.py) | Contar 1 a 10 | range(1,11) |
# | [3](../ejercicios/E03_ejercicio3.py) | Sumar 1 a n | Acumulador antes del for |
# | [4](../ejercicios/E03_ejercicio4.py) | Pedir números hasta 0 | while sin break |
# | [5](../ejercicios/E03_ejercicio5.py) | Repetir hasta 0 | while True y break |
# | [6](../ejercicios/E03_ejercicio6.py) | Recorrer palabra | for caracter in palabra |
# | [7](../ejercicios/E03_ejercicio7.py) | Índices y caracteres | range(len(palabra)) |

# Ejemplo del acumulador con entrada n=5:

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = int(input("Numero: "))
    suma = 0
    for i in range(1, numero + 1):
        suma += i
    print(f"Resultado: {suma}")  # 15


# El +1 incluye el último número. Se supone n positivo; el archivo del ejercicio valida ese requisito.

# ## 12. Reto: monitorización de varios servidores

# Objetivo: pedir el número de servidores, leer CPU de cada uno, contar alertas a partir de 80 y calcular la media.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cantidad = int(input("Cantidad de servidores: "))
    alertas = 0  # Contador
    suma_cpu = 0  # Acumulador

    if cantidad > 0:
        for i in range(1, cantidad + 1):
            cpu = float(input(f"CPU del servidor {i}: "))
            suma_cpu += cpu
            if cpu >= 80:
                print("ALERTA")
                alertas += 1
            else:
                print("Estado correcto")

        # El resumen está fuera del for, pero dentro del if.
        media = suma_cpu / cantidad
        print(f"Servidores: {cantidad}")
        print(f"Servidores en alerta: {alertas}")
        print(f"CPU media: {media:.2f}%")
    else:
        print("Cantidad incorrecta")


# Prueba: cantidad 3 y CPU 45, 85 y 95.

# | Vuelta | CPU | suma_cpu | alertas |
# |---|---|---|---|
# | 1 | 45 | 45 | 0 |
# | 2 | 85 | 130 | 1 |
# | 3 | 95 | 225 | 2 |

# Resultado final: 3 servidores, 2 alertas y CPU media 75.00%. La condición cantidad > 0 evita dividir entre cero. Los porcentajes se suponen válidos en este ejemplo; el archivo ejecutable añade validación del intervalo.

# [Versión ejecutable](../ejercicios-extra/02_monitor_varios.py).

# ## 13. Resumen para examen

# | Si el ejercicio pide... | Piensa en... |
# |---|---|
# | Repetir n veces | for i in range(n) |
# | Contar del 1 al n | range(1,n+1) |
# | Contar sucesos | contador += 1 |
# | Sumar datos | suma += valor |
# | Calcular media | suma / cantidad, si cantidad > 0 |
# | Repetir hasta un valor | while |
# | Salir de un menú | break |
# | Saltar un caso | continue |
# | Recorrer texto | for caracter in texto |
# | Mostrar índice y carácter | for i in range(len(texto)) |

# Comprueba siempre qué está dentro y fuera del bucle, si el límite final se incluye, si se actualiza la condición y si el acumulador se inicializa correctamente.

