# -*- coding: utf-8 -*-
# APUNTES DE ESTUDIO — ejemplos independientes.
# Cada bloque Python está protegido por if False para evitar ejecutar todos
# los ejemplos a la vez (algunos piden datos o ilustran errores).
# Para probar uno, copia solo su código indentado a otro .py, quitando
# los cuatro espacios iniciales comunes, o cambia su if False a if True.
# Los ejemplos que dependen de los anteriores deben probarse juntos.

# # Tema 1 · Introducción a Python — teoría desarrollada

# [Volver al tema](../README.md) · [Índice general](../../README.md) · [Ejercicios E01](../ejercicios/)

# Este documento está pensado para estudiar desde cero y para consultar ejemplos durante el examen. No memorices únicamente el código: intenta anticipar la salida, ejecutarlo y cambiar sus valores.

# ## Índice
# - [1. Entorno de trabajo](#1-entorno-de-trabajo)
# - [2. Variables y tipos de datos](#2-variables-y-tipos-de-datos)
# - [3. Cadenas de texto](#3-cadenas-de-texto)
# - [4. Booleanos y condiciones](#4-booleanos-y-condiciones)
# - [5. Entrada y conversiones](#5-entrada-y-conversiones)
# - [6. Operaciones matemáticas](#6-operaciones-matemáticas)
# - [7. Repaso integrado](#7-repaso-integrado)

# ## 1. Entorno de trabajo

# Python ejecuta las instrucciones de un archivo con extensión .py. VS Code es el editor; el intérprete de Python es quien ejecuta el programa. No necesitas Live Server.

# Comprueba la instalación:

# Comandos de terminal (no Python):
# python --version
# # En Linux suele utilizarse:
# python3 --version


# Crea un archivo .py, guárdalo con Ctrl+S y pulsa con el botón derecho sobre el código: **Run Python File in Terminal**. También puedes usar la terminal, situándote en la carpeta correspondiente:

# Comandos de terminal (no Python):
# python archivo.py
# # En Linux:
# python3 archivo.py


# Si VS Code pide un intérprete, abre Ctrl+Shift+P, escribe Python: Select Interpreter y selecciona la instalación disponible. Si el programa pide datos con input(), escríbelos en la terminal y pulsa Enter.

# ## 2. Variables y tipos de datos

# ### 2.1. Qué es una variable

# Una variable es un nombre que referencia un valor. Permite conservar información y reutilizarla sin volver a escribirla.

if False:  # Ejemplo independiente; activar solo para probarlo.
    # El signo = asigna el valor de la derecha al nombre de la izquierda.
    servidor = "SRV01"
    puerto = 22
    temperatura = 36.5
    activo = True
    sin_dato = None


# Python determina el tipo del valor en tiempo de ejecución. No necesitas declarar un tipo de antemano.

# | Tipo | Significado | Ejemplo | Uso en ASIR |
# |---|---|---|---|
# | str | Texto | "SRV01" | Nombre, IP, dominio |
# | int | Entero | 22 | Puerto, usuarios |
# | float | Decimal | 36.5 | Temperatura, porcentaje |
# | bool | Lógico | True | Estado de un servicio |
# | NoneType | Ausencia de valor | None | Dato no disponible |

# Usa nombres descriptivos, sin espacios, y distingue mayúsculas de minúsculas.

# ### 2.2. Mostrar información con print()

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    puerto = 22

    print(servidor)  # Muestra el valor guardado: SRV01
    print("servidor")  # Muestra literalmente la palabra servidor
    print("Puerto:", puerto)  # Muestra texto y valor separados por un espacio


# Salida:

# Resultado esperado:
# SRV01
# servidor
# Puerto: 22


# Las comillas indican texto literal; sin ellas Python busca el nombre de la variable.

# ### 2.3. Comprobar el tipo con type()

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    puerto = 22
    temperatura = 36.5
    activo = True

    print(type(servidor))
    print(type(puerto))
    print(type(temperatura))
    print(type(activo))


# Salida:

# Resultado esperado:
# <class 'str'>
# <class 'int'>
# <class 'float'>
# <class 'bool'>


# Importante: type() devuelve información del tipo; no convierte el valor.

# ### 2.4. Reasignar valores

if False:  # Ejemplo independiente; activar solo para probarlo.
    puerto = 22
    print(puerto)  # 22

    puerto = 443
    print(puerto)  # 443

    puerto = "HTTPS"
    print(type(puerto))  # str


# El nombre es el mismo pero ahora referencia otro valor. Aunque es posible cambiar el tipo, conviene mantener una finalidad coherente para cada variable.

# ### 2.5. Indentación y comentarios

# Python usa los espacios iniciales para delimitar bloques. Normalmente se utilizan cuatro espacios por nivel.

if False:  # Ejemplo independiente; activar solo para probarlo.
    activo = True

    if activo:
        print("Encendido")  # Dentro del if

    print("Fin")  # Fuera del if


# Una indentación inesperada provoca IndentationError. El símbolo # inicia un comentario hasta el final de la línea. Los comentarios explican por qué hacemos algo, no se ejecutan.

# [Ejercicio 1: variables y tipos](../ejercicios/E01_ejercicio1.py).

# ## 3. Cadenas de texto

# ### 3.1. F-strings

# Sin f-string:

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    puerto = 22
    print("El servidor", servidor, "utiliza el puerto", puerto)


# Con f-string:

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    puerto = 22
    # La f activa el formato; las llaves contienen variables o expresiones.
    print(f"El servidor {servidor} utiliza el puerto {puerto}")


# Ambas formas producen: El servidor SRV01 utiliza el puerto 22.

if False:  # Ejemplo independiente; activar solo para probarlo.
    temperatura = 36.5678
    print(f"Temperatura: {temperatura:.2f} grados")  # 36.57
    print(temperatura)  # 36.5678: el formato no cambia el valor original


# :.2f muestra dos decimales. También puedes incluir operaciones: print(f"Total: {10 + 5}") muestra Total: 15.

# ### 3.2. Métodos lower(), upper() y replace()

# Los métodos son operaciones sobre un objeto. Las cadenas son inmutables: estos métodos devuelven un texto nuevo.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SERVIDOR-WEB"

    print(servidor.lower())  # servidor-web
    print(servidor)  # SERVIDOR-WEB: no se ha modificado

    servidor = servidor.lower()  # Guardamos el nuevo resultado
    print(servidor)  # servidor-web
    print(servidor.upper())  # SERVIDOR-WEB


# Para sustituir una parte del texto:

if False:  # Ejemplo independiente; activar solo para probarlo.
    dominio = "servidor.empresa.local"
    # Primer argumento: texto a buscar. Segundo: texto nuevo.
    dominio = dominio.replace("local", "com")
    print(dominio)  # servidor.empresa.com


# Error típico: llamar a texto.lower() o texto.replace() y esperar que la variable cambie sin reasignarla.

# ### 3.3. Índices positivos y negativos

# Para servidor = "SRV01":

# | Índice positivo | 0 | 1 | 2 | 3 | 4 |
# |---|---|---|---|---|---|
# | Carácter | S | R | V | 0 | 1 |
# | Índice negativo | -5 | -4 | -3 | -2 | -1 |

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    print(servidor[0])  # S
    print(servidor[1])  # R
    print(servidor[-1])  # 1
    print(servidor[-2])  # 0


# El primer índice es 0, no 1. Si accedes a servidor[5], se produce IndexError. No puedes escribir servidor[0] = "X": una cadena no admite la modificación directa de caracteres.

# ### 3.4. Longitud con len()

if False:  # Ejemplo independiente; activar solo para probarlo.
    print(len("SRV01"))  # 5
    print(len("Hola Mundo"))  # 10: los espacios cuentan


# len() devuelve la cantidad de caracteres; la última posición positiva es len(texto)-1, si no está vacío.

# ### 3.5. Buscar con in y not in

if False:  # Ejemplo independiente; activar solo para probarlo.
    registro = "Error de conexion SSH"
    print("SSH" in registro)  # True
    print("FTP" in registro)  # False
    print("FTP" not in registro)  # True
    print("ssh" in registro)  # False: distingue mayúsculas
    print("ssh" in registro.lower())  # True


# in devuelve un booleano. Podemos utilizarlo en una condición:

if False:  # Ejemplo independiente; activar solo para probarlo.
    registro = "ERROR: Fallo de conexion SSH"
    if "error" in registro.lower():
        print("Se ha detectado una incidencia")
    else:
        print("No hay incidencias")


# ### 3.6. Concatenación

# Concatenar consiste en unir cadenas. El operador + une textos; no introduce espacios automáticamente.

if False:  # Ejemplo independiente; activar solo para probarlo.
    nombre = "Pedro"
    apellido = "Garcia"
    nombre_completo = nombre + " " + apellido
    print(nombre_completo)  # Pedro Garcia

    host = "srv01"
    dominio = "empresa.local"
    print(host + "." + dominio)  # srv01.empresa.local
    print(f"{host}.{dominio}")  # Mismo resultado


# ### 3.7. Slicing: extraer fragmentos

# Sintaxis: cadena[inicio:fin:paso]. El inicio se incluye; el fin se excluye; el paso indica cuánto avanzamos. Si se omite el paso, vale 1.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    print(servidor[0:3])  # SRV: índices 0, 1, 2
    print(servidor[3:5])  # 01
    print(servidor[:3])  # Desde el comienzo hasta antes de 3
    print(servidor[3:])  # Desde 3 hasta el final
    print(servidor[::2])  # SV1: saltamos de dos en dos
    print(servidor[::-1])  # 10VRS: recorrer al revés


# Ejemplo de inversión:

if False:  # Ejemplo independiente; activar solo para probarlo.
    mensaje = "Hola Mundo"
    print(mensaje[::-1])  # odnuM aloH


# Los cortes generan una cadena nueva. El paso no puede ser cero.

# ### 3.8. Recorrer caracteres con for

# Adelanto de bucles:

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = "SRV01"
    for caracter in servidor:
        print(caracter)  # S, R, V, 0, 1 en líneas distintas


# Si necesitamos el índice:

if False:  # Ejemplo independiente; activar solo para probarlo.
    for i in range(len(servidor)):
        print(f"Posicion {i}: {servidor[i]}")


# Salida:

# Resultado esperado:
# Posicion 0: S
# Posicion 1: R
# Posicion 2: V
# Posicion 3: 0
# Posicion 4: 1


# [Ejercicio 2: cadenas](../ejercicios/E01_ejercicio2.py).

# ## 4. Booleanos y condiciones

# ### 4.1. True y False

# El tipo bool tiene dos valores: True y False. Se escriben sin comillas y con inicial mayúscula.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor_activo = True
    usuario_bloqueado = False
    print(type(servidor_activo))  # bool
    print(type("True"))  # str: las comillas hacen que sea texto


# ### 4.2. if y else

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor_activo = True
    if servidor_activo:
        print("Servidor encendido")
    else:
        print("Servidor apagado")

    print("Fin del programa")  # Siempre se ejecuta


# Si activo vale True, sale Servidor encendido y Fin del programa. Si vale False, sale Servidor apagado y Fin del programa.

# La forma if servidor_activo == True también funciona con un booleano, pero es redundante.

# ### 4.3. Asignación frente a comparación

# | Operador | Función | Ejemplo |
# |---|---|---|
# | = | Asigna | puerto = 22 |
# | == | Compara igualdad | puerto == 22 |
# | != | Distinto | puerto != 80 |
# | > | Mayor | 10 > 5 |
# | < | Menor | 5 < 10 |
# | >= | Mayor o igual | 80 >= 80 |
# | <= | Menor o igual | 10 <= 10 |

if False:  # Ejemplo independiente; activar solo para probarlo.
    puerto = 22
    print(puerto == 22)  # True
    print(puerto == 80)  # False


# Una comparación produce un booleano.

# ### 4.4. Operadores lógicos

# - and: ambas condiciones deben ser verdaderas.
# - or: basta con que una sea verdadera.
# - not: invierte el valor lógico.

# | A | B | A and B | A or B |
# |---|---|---|---|
# | True | True | True | True |
# | True | False | False | True |
# | False | True | False | True |
# | False | False | False | False |

if False:  # Ejemplo independiente; activar solo para probarlo.
    usuario_correcto = True
    contrasena_correcta = False
    # Se necesitan las dos comprobaciones correctas.
    if usuario_correcto and contrasena_correcta:
        print("Acceso permitido")
    else:
        print("Acceso denegado")


# Resultado: Acceso denegado.

if False:  # Ejemplo independiente; activar solo para probarlo.
    es_administrador = False
    es_tecnico = True
    # Basta uno de los dos perfiles autorizados.
    if es_administrador or es_tecnico:
        print("Acceso permitido")
    else:
        print("Acceso denegado")


# Resultado: Acceso permitido.

if False:  # Ejemplo independiente; activar solo para probarlo.
    firewall_activado = False
    if not firewall_activado:  # not False se convierte en True
        print("ALERTA: Firewall desactivado")


# ### 4.5. Ejemplo de monitorización

if False:  # Ejemplo independiente; activar solo para probarlo.
    cpu = 90
    ram = 65
    servidor_activo = True

    # Primera condición independiente: estado.
    if servidor_activo:
        print("Servidor funcionando")
    else:
        print("Servidor apagado")

    # Segunda condición: alerta si cualquiera alcanza el límite.
    if cpu >= 80 or ram >= 80:
        print("Alerta de recursos")
    else:
        print("Recursos correctos")


# Salida:

# Resultado esperado:
# Servidor funcionando
# Alerta de recursos


# Si la CPU y la RAM son inferiores a 80, no habrá alerta. Si una vale exactamente 80, sí la habrá.

# [Ejercicio 3: booleanos](../ejercicios/E01_ejercicio3.py).

# ## 5. Entrada y conversiones

# ### 5.1. input(): solicitar información

if False:  # Ejemplo independiente; activar solo para probarlo.
    nombre = input("Introduce tu nombre: ")
    print(f"Bienvenido {nombre}")


# El programa espera hasta que escribas y pulses Enter. input() **siempre devuelve str**.

# ### 5.2. Error típico: sumar textos

if False:  # Ejemplo independiente; activar solo para probarlo.
    saldo = input("Saldo: ")
    incremento = input("Incremento: ")
    print(saldo + incremento)


# Si escribes 100 y 25, sale 10025, no 125. Python concatena dos cadenas. Para sumar hay que convertir.

# ### 5.3. int(): convertir a entero

# Forma desglosada:

if False:  # Ejemplo independiente; activar solo para probarlo.
    edad = input("Edad: ")  # Si escribes 19, guarda "19" (str)
    edad = int(edad)  # Ahora guarda 19 (int)
    print(edad + 1)  # 20


# Forma abreviada:

if False:  # Ejemplo independiente; activar solo para probarlo.
    edad = int(input("Edad: "))
    print(edad + 1)


# Python ejecuta primero input(), luego int(), y asigna el entero a edad.

# ### 5.4. float(): convertir a decimal

if False:  # Ejemplo independiente; activar solo para probarlo.
    saldo = float(input("Saldo: "))
    incremento = float(input("Incremento: "))
    total = saldo + incremento
    print(f"Saldo total: {total:.2f} euros")


# Prueba: 100 y 25.50 -> Saldo total: 125.50 euros. Para decimales utiliza punto, no coma.

# ### 5.5. str(): convertir a texto

if False:  # Ejemplo independiente; activar solo para probarlo.
    ip = "192.168.1.10"
    puerto = 8080
    direccion = ip + ":" + str(puerto)
    print(direccion)  # 192.168.1.10:8080
    print(f"{ip}:{puerto}")  # Alternativa con f-string


# Sin str(puerto), la concatenación de texto y entero produce TypeError.

# ### 5.6. bool(): evaluar si un valor es verdadero

if False:  # Ejemplo independiente; activar solo para probarlo.
    print(bool(1))  # True
    print(bool(0))  # False
    print(bool(""))  # False
    print(bool("Hola"))  # True
    print(bool("False"))  # True: cadena no vacía


# No utilices bool(input()) para interpretar directamente respuestas como "False" o "no". Compara el texto explícitamente cuando sea necesario.

# ### 5.7. Errores de conversión

# | Expresión | Resultado |
# |---|---|
# | int("25") | 25 |
# | int("25.5") | ValueError |
# | float("25.5") | 25.5 |
# | float("25,5") | ValueError |
# | int(25.9) | 25 |
# | float("Hola") | ValueError |

# int() aplicado a un float trunca hacia cero, no redondea. Si el usuario introduce letras en int(input()), se produce ValueError. Más adelante estudiaremos try/except.

# ## 6. Operaciones matemáticas

# Con a = 10 y b = 3:

# | Operador | Significado | Resultado |
# |---|---|---|
# | + | Suma | 13 |
# | - | Resta | 7 |
# | * | Multiplicación | 30 |
# | / | División real | 3.333... |
# | // | Cociente redondeado hacia abajo | 3 |
# | % | Resto | 1 |
# | ** | Potencia | 1000 |

# El operador % no calcula porcentajes. En 17 % 5, 17 = 5 * 3 + 2, por tanto el resto es 2.

if False:  # Ejemplo independiente; activar solo para probarlo.
    numero = int(input("Número: "))
    if numero % 2 == 0:
        print("Par")
    else:
        print("Impar")


# Si introduces 10, sale Par; si introduces 7, Impar. No dividas entre cero.

# ### Ejemplo: calcular un importe

if False:  # Ejemplo independiente; activar solo para probarlo.
    precio = float(input("Precio: "))  # Puede tener decimales
    cantidad = int(input("Cantidad: "))  # Número entero de unidades
    importe = precio * cantidad
    print(f"Importe total: {importe:.2f} euros")


# Prueba: 25.50 y 3 -> 76.50 euros.

# ### Ejemplo: edad aproximada

if False:  # Ejemplo independiente; activar solo para probarlo.
    nombre = input("Nombre: ")
    nacimiento = int(input("Año de nacimiento: "))
    edad = 2026 - nacimiento
    print(f"{nombre}, tienes aproximadamente {edad} años.")


# Con Ana y 2006 sale 20 años. Es aproximada porque no se comprueba la fecha de cumpleaños; 2026 es el año de referencia de nuestro ejercicio.

# [Ejercicio 4: importe](../ejercicios/E01_ejercicio4.py) · [Ejercicio 5: edad](../ejercicios/E01_ejercicio5.py).

# ## 7. Repaso integrado

# ### Monitor de almacenamiento

# Objetivo: solicitar capacidad y ocupación; calcular espacio libre y porcentaje; alertar al alcanzar 80%.

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = input("Servidor: ")
    total = float(input("Capacidad total (GB): "))
    ocupado = float(input("Ocupado (GB): "))

    # Validamos antes de dividir: el total debe ser positivo.
    if total <= 0 or ocupado < 0 or ocupado > total:
        print("Datos incorrectos")
    else:
        libre = total - ocupado
        porcentaje = ocupado / total * 100
        print(f"Servidor: {servidor.upper()}")
        print(f"Libre: {libre:.2f} GB")
        print(f"Ocupacion: {porcentaje:.2f}%")

        if porcentaje >= 80:
            print("ALERTA: Poco espacio disponible")
        else:
            print("Almacenamiento correcto")


# Con SRV01, 500 y 425, obtenemos 75.00 GB libres y 85.00% ocupado. Se muestra la alerta.

# ### Monitor de temperatura y usuarios

if False:  # Ejemplo independiente; activar solo para probarlo.
    servidor = input("Servidor: ")
    temperatura = float(input("Temperatura: "))
    usuarios = int(input("Usuarios: "))

    print(f"Servidor: {servidor}")
    if temperatura >= 80 or usuarios > 100:
        print("ALERTA: Revisar servidor")
    else:
        print("Servidor correcto")


# Con temperatura 75.5 y 120 usuarios se activa la alerta: basta una condición verdadera. Con 75.5 y 100 usuarios no se activa. El límite de temperatura sí incluye 80.

# ### Antes de pasar de tema

# Comprueba que sabes explicar qué devuelve input(), por qué hay que convertir, por qué lower() no modifica el texto, cómo funcionan los índices, la diferencia entre = y ==, entre and y or, y entre /, // y %. Los ejemplos de entrada presuponen datos numéricos válidos, salvo las comprobaciones explícitas.

# [Retos adicionales](../ejercicios-extra/) · [Repaso general](../../repaso/README.md)

