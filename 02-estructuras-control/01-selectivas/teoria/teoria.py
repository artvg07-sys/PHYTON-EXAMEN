# -*- coding: utf-8 -*-
# APUNTES DE ESTUDIO — ejemplos independientes.
# Cada bloque Python está protegido por if False para evitar ejecutar todos
# los ejemplos a la vez (algunos piden datos o ilustran errores).
# Para probar uno, copia solo su código indentado a otro .py, quitando
# los cuatro espacios iniciales comunes, o cambia su if False a if True.
# Los ejemplos que dependen de los anteriores deben probarse juntos.

# # Tema 2 · Estructuras selectivas — teoría desarrollada

# [Volver al tema](../README.md) · [Índice general](../../../README.md) · [Ejercicios E02](../ejercicios/)

# Las estructuras selectivas permiten tomar decisiones. Antes de programar, identifica qué condición debe cumplirse, qué debe ocurrir si se cumple y qué debe ocurrir si no se cumple.

# ## 1. Selectiva simple: if

# No es obligatorio utilizar else. El if ejecuta su bloque solamente si la condición es verdadera.

if False:  # Ejemplo independiente; activar solo para probarlo.
    edad = int(input("Introduce tu edad: "))
    if edad >= 18:
        print("Eres adulto")
        print("Puedes acceder")

    print("Fin del programa")


# Si escribes 20:

# Resultado esperado:
# Eres adulto
# Puedes acceder
# Fin del programa


# Si escribes 15:

# Resultado esperado:
# Fin del programa


# La última instrucción no está indentada dentro del if, por eso se ejecuta en ambos casos. Los dos puntos abren el bloque; normalmente usamos cuatro espacios.

# ## 2. Selectiva doble: if y else

# Cuando tenemos dos alternativas excluyentes, utilizamos else.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = int(input("Uso de CPU: "))
    if cpu >= 80:
        print("Alerta de CPU")
    else:
        print("CPU funcionando correctamente")


# | CPU | Condición cpu >= 80 | Salida |
# |---|---|---|
# | 79 | False | CPU funcionando correctamente |
# | 80 | True | Alerta de CPU |
# | 95 | True | Alerta de CPU |

# Python evalúa la condición una vez y ejecuta una sola rama. Else no lleva condición.

# ## 3. Condiciones compuestas

# ### 3.1. and, or y not

if False:  # Ejemplo independiente; activar solo para probarlo.
    edad = 20
    saldo = 100
    if edad >= 18 and saldo > 0:
        print("Acceso permitido")
    else:
        print("Acceso denegado")


# Aquí necesitamos los dos requisitos. Si edad=17 y saldo=100, no se permite el acceso. Si edad=20 y saldo=0, tampoco.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = 70
    ram = 90
    if cpu >= 80 or ram >= 80:
        print("Alerta")
    else:
        print("Normal")


# En este caso basta uno de los recursos, por eso sale Alerta.

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuario_bloqueado = False
    if not usuario_bloqueado:
        print("Puede iniciar sesión")


# ### 3.2. Combinar operadores y paréntesis

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuario_correcto = True
    contrasena_correcta = False
    clave_recuperacion_correcta = True

    if (usuario_correcto and contrasena_correcta) or clave_recuperacion_correcta:
        print("Acceso permitido")
    else:
        print("Acceso denegado")


# Evaluación conceptual:
# 1. True and False -> False.
# 2. False or True -> True.
# 3. Se muestra Acceso permitido.

# Es una simulación didáctica de dos vías de acceso, no un sistema de autenticación real. Los paréntesis permiten entender el agrupamiento. En Python not tiene prioridad sobre and, y and sobre or.

# ## 4. Selectivas anidadas

# Una condición anidada consiste en colocar un if dentro de otro bloque condicional.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor_activo = True
    temperatura = 85

    if servidor_activo:
        print("Servidor encendido")

        # Solo comprobamos la temperatura si está encendido.
        if temperatura >= 80:
            print("Alerta de temperatura")
        else:
            print("Temperatura correcta")
    else:
        print("Servidor apagado")


# Salida:

# Resultado esperado:
# Servidor encendido
# Alerta de temperatura


# Si activo=False, solamente se imprime Servidor apagado; ni siquiera se evalúa el if interior. El segundo if tiene cuatro espacios adicionales. Cada else debe alinearse con su if correspondiente.

# | Activo | Temperatura | Resultado |
# |---|---|---|
# | True | 85 | Encendido y alerta |
# | True | 65 | Encendido y temperatura correcta |
# | False | 85 | Apagado |

# ## 5. Selectiva múltiple: elif

# elif significa else if. Si el primer if es falso, Python comprueba la siguiente condición, hasta encontrar una verdadera o llegar al else.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = int(input("Uso de CPU: "))

    if cpu >= 90:
        print("Estado critico")
    elif cpu >= 80:
        print("Estado de alerta")
    elif cpu >= 50:
        print("Estado moderado")
    else:
        print("Estado normal")


# Para CPU=85:
# 1. 85 >= 90 -> False.
# 2. 85 >= 80 -> True. Se imprime Estado de alerta.
# 3. No se evalúa el siguiente elif ni se ejecuta else.

# | CPU | Resultado |
# |---|---|
# | 49 | Normal |
# | 50 | Moderado |
# | 79 | Moderado |
# | 80 | Alerta |
# | 89 | Alerta |
# | 90 | Crítico |

# ### 5.1. Importancia del orden

# Incorrecto para esta clasificación:

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = 95
    if cpu >= 50:
        print("Moderado")
    elif cpu >= 90:
        print("Critico")


# Sale Moderado porque la primera condición ya es verdadera. Para umbrales inferiores que se solapan, comprueba los mayores primero.

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = 95
    if cpu >= 90:
        print("Critico")
    elif cpu >= 50:
        print("Moderado")


# Ahora sale Critico.

# ### 5.2. Diferencia entre if independientes y elif

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = 10
    if numero > 5:
        print("Mayor que 5")
    if numero > 8:
        print("Mayor que 8")


# Salida:

# Resultado esperado:
# Mayor que 5
# Mayor que 8


# Los dos if se comprueban de manera independiente.

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = 10
    if numero > 5:
        print("Mayor que 5")
    elif numero > 8:
        print("Mayor que 8")


# Salida: Mayor que 5. Una cadena if/elif/else ejecuta como máximo una rama.

# ## 6. Selector múltiple: match y case

# Disponible a partir de Python 3.10. Es muy útil cuando elegimos entre valores concretos, como un menú.

if False:  # Ejemplo independiente; activar solo para probarlo.
    print("1. Crear usuario")
    print("2. Eliminar usuario")
    print("3. Salir")

    opcion = int(input("Selecciona una opcion: "))

    match opcion:
        case 1:
            print("Creando usuario")
        case 2:
            print("Eliminando usuario")
        case 3:
            print("Saliendo del programa")
        case _:
            print("Opcion incorrecta")


# - match examina la opción.
# - case 1 coincide con el entero 1.
# - case _ actúa como alternativa por defecto.
# - No se necesita break para impedir que se ejecuten los demás case.
# - El programa solo muestra mensajes; no administra usuarios reales.

# Si usamos input sin int(), debemos comparar con cadenas:

if False:  # Ejemplo independiente; activar solo para probarlo.
    opcion = input("Opción: ")
    match opcion:
        case "1":
            print("Crear")
        case "2":
            print("Eliminar")
        case _:
            print("Incorrecta")


# Esto evita errores de conversión cuando solo necesitamos opciones de texto. El menú se ejecuta una vez; para repetirlo utilizaremos while.

# ## 7. Elegir la estructura adecuada

# | Necesidad | Estructura |
# |---|---|
# | Comprobar algo, sin alternativa | if |
# | Dos resultados excluyentes | if/else |
# | Varias condiciones alternativas | if/elif/else |
# | Condición que depende de otra | if anidado |
# | Varias comprobaciones independientes | Varios if |
# | Menú de opciones concretas | match/case |

# ## 8. Ejercicios E02: planteamiento y pruebas

# | Ejercicio | Objetivo | Idea | Prueba clave |
# |---|---|---|---|
# | [1](../ejercicios/E02_ejercicio1.py) | Mayoría de edad | int + if/else | 18 -> mayor |
# | [2](../ejercicios/E02_ejercicio2.py) | Positivo, negativo o cero | if >0, elif <0, else | 0 -> cero |
# | [3](../ejercicios/E02_ejercicio3.py) | Acceso por edad y saldo | int, float, and | 20 y 0 -> denegado |
# | [4](../ejercicios/E02_ejercicio4.py) | Comparar números | if/elif/else | 10 y 10 -> iguales |
# | [5](../ejercicios/E02_ejercicio5.py) | Menú | match/case | opción 8 -> incorrecta |

# Los códigos completos, con comentarios, están en los enlaces. Intenta resolverlos antes de abrir la solución.

# ## 9. Reto de ASIR: clasificar el estado de un servidor

# Objetivo: CPU o RAM >=90 indica estado crítico; si no, cualquiera >=80 indica alerta; ambos por debajo de 80 indica normal.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = input("Nombre del servidor: ")
    cpu = float(input("Uso de CPU: "))
    ram = float(input("Uso de RAM: "))

    print(f"Servidor: {servidor.upper()}")
    print(f"CPU: {cpu}%")
    print(f"RAM: {ram}%")

    if cpu < 0 or cpu > 100 or ram < 0 or ram > 100:
        print("Porcentajes incorrectos")
    elif cpu >= 90 or ram >= 90:
        print("Estado: Critico")
    elif cpu >= 80 or ram >= 80:
        print("Estado: Alerta")
    else:
        print("Estado: Normal")


# Primero se validan los límites, después la condición más grave. Los porcentajes se introducen a mano, no son mediciones reales.

# | CPU | RAM | Estado |
# |---|---|---|
# | 45 | 85 | Alerta |
# | 75 | 90 | Crítico |
# | 79 | 79 | Normal |
# | 120 | 30 | Incorrecto |

# [Versión ejecutable del reto](../ejercicios-extra/01_monitor_servidor.py).

# ## 10. Errores típicos de examen

# - Utilizar = en lugar de == al comparar.
# - Olvidar : o los cuatro espacios.
# - Confundir > con >=.
# - Escribir or cuando ambos requisitos son obligatorios.
# - Colocar un umbral general antes del específico.
# - Creer que un print fuera del bloque depende del if.
# - Comparar input() con enteros sin conversión.
# - Usar case 1 con una opción que contiene el texto "1".

# Para estudiar, modifica los valores de los ejemplos y predice qué rama se ejecutará antes de probarlo.

