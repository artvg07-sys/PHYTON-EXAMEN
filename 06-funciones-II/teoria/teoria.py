# -*- coding: utf-8 -*-
# TEMA 7 — FUNCIONES II: CREACIÓN DE FUNCIONES PROPIAS
# Temario: https://angoies.github.io/zonaPython/Bl.01/05_intro_python_funciones_II/
# E07: https://angoies.github.io/zonaPython/Bl.01/ejercicios/07_ejercicios_funciones/
#
# Cada bloque if False contiene un ejemplo. Activa solo el que quieras
# probar cambiando False a True, o copia su código sin la indentación
# exterior. Las funciones y llamadas de cada bloque son independientes.
# Los ejemplos marcados como ampliación complementan el temario.

# ============================================================
# 1. PARA QUÉ SIRVEN LAS FUNCIONES
# ============================================================
# Una función agrupa instrucciones reutilizables para una tarea concreta.
# Ya usamos funciones incorporadas (print, len, int) y de módulos (os).
# Ahora aprenderemos a crear las nuestras con def.
# Sin funciones repetiríamos print("-" * 25) muchas veces.
if False:
    def imprime_separador_simple():
        print("-" * 25)

    imprime_separador_simple()
    print("INFORMACION DEL SERVIDOR")
    imprime_separador_simple()
    print("Servidor: SRV01")
    imprime_separador_simple()
# Resultado:
# -------------------------
# INFORMACION DEL SERVIDOR
# -------------------------
# Servidor: SRV01
# -------------------------
# Si cambiamos la función, todas las llamadas usan el nuevo separador.

# ============================================================
# 2. FUNCIONES SIN PARÁMETROS
# ============================================================
# def define una función; después va el nombre, (), y dos puntos.
# Cuatro espacios delimitan el cuerpo de la función.
# Definir una función no ejecuta su cuerpo. Hay que invocarla.
if False:
    def saludar():
        print("Bienvenido al sistema")

    saludar()
    saludar()
    saludar()
# Salida: Bienvenido al sistema, tres veces.
# Sin las llamadas saludar() no aparecería nada.
# saludar (sin paréntesis) referencia la función, no la ejecuta.
# Define la función antes de la llamada que la necesita.

# ============================================================
# 3. FUNCIONES CON UN PARÁMETRO
# ============================================================
# Parámetro: variable que recibe información al llamar a una función.
# Argumento: dato concreto que proporcionamos en la llamada.
if False:
    def saludar(nombre):
        print(f"Bienvenido, {nombre}")

    saludar("Pedro")
    saludar("Ana")
    saludar("Luis")
# Resultado:
# Bienvenido, Pedro
# Bienvenido, Ana
# Bienvenido, Luis
# En cada llamada nombre recibe un valor diferente.
#
# Ejemplo del temario: longitud configurable.
if False:
    def imprime_separador(longitud):
        print("-" * longitud)

    imprime_separador(5)
    imprime_separador(10)
    tam = 15
    imprime_separador(tam)
    imprime_separador(tam * 2)
# Resultado:
# -----
# ----------
# ---------------
# ------------------------------
# Argumentos: literal 5, literal 10, variable tam o expresión tam * 2.
# Si longitud es obligatorio y llamamos imprime_separador(), TypeError.

# ============================================================
# 4. FUNCIONES CON MÚLTIPLES PARÁMETROS
# ============================================================
if False:
    def imprime_linea(letra, longitud):
        print(letra * longitud)

    imprime_linea("*", 5)
    imprime_linea("#", 10)
    imprime_linea("=", 15)
# Resultado:
# *****
# ##########
# ===============
# Posicionales: la primera posición corresponde a letra, la segunda
# a longitud. Los nombres de los parámetros no se escriben en la llamada.
#
# Argumentos con nombre (keyword arguments): se especifica el parámetro.
if False:
    def imprime_linea(letra, longitud):
        print(letra * longitud)

    imprime_linea(letra="*", longitud=5)
    imprime_linea(longitud=5, letra="*")
# Ambas llamadas imprimen *****. El orden de los argumentos con nombre
# no importa; no puedes dar dos valores al mismo parámetro.
#
# Ejemplo aplicado a ASIR.
if False:
    def mostrar_servidor(nombre, ip, puerto):
        print(f"Servidor: {nombre}")
        print(f"IP: {ip}")
        print(f"Puerto: {puerto}")

    mostrar_servidor("SRV01", "192.168.1.10", 22)
# Resultado:
# Servidor: SRV01
# IP: 192.168.1.10
# Puerto: 22

# ============================================================
# 5. UNA FUNCIÓN PUEDE UTILIZAR OTRA FUNCIÓN
# ============================================================
if False:
    def imprime_linea(letra, longitud):
        print(letra * longitud)

    def imprime_cabecera(titulo):
        imprime_linea("+", 10)
        print(titulo)
        imprime_linea("-", 10)

    imprime_cabecera("Latencias")
    imprime_cabecera("Usuarios")
# Resultado:
# ++++++++++
# Latencias
# ----------
# ++++++++++
# Usuarios
# ----------
# La cabecera delega la tarea de imprimir líneas a imprime_linea.
# Así separamos responsabilidades. Al llamar imprime_cabecera, Python
# ejecuta la primera llamada interna, el print y la segunda llamada.
# Cada función debe estar disponible en el momento de ser invocada.

# ============================================================
# 6. RETURN: DEVOLVER UN RESULTADO
# ============================================================
# print muestra información por pantalla.
# return entrega un valor al código que llamó a la función y termina
# esa ejecución de la función. No imprime automáticamente.
if False:
    def sumar(a, b):
        return a + b

    resultado = sumar(10, 5)
    print(resultado)  # 15
    print(resultado * 2)  # 30
# Python calcula a+b, devuelve 15, lo asigna a resultado y continúa.
# Si llamas sumar(10,5) sin print ni asignación, el valor se descarta
# en un script normal.
#
# Diferencia entre print y return.
if False:
    def sumar_mostrando(a, b):
        print(a + b)

    resultado = sumar_mostrando(10, 5)
    print(resultado)
# Salida:
# 15
# None
# No hay return explícito: Python devuelve None.
# No podemos multiplicar resultado por 2 en este ejemplo.
if False:
    def sumar_devolviendo(a, b):
        return a + b

    resultado = sumar_devolviendo(10, 5)
    print(resultado)
# Salida: 15. Ahora resultado es int y se puede reutilizar.
#
# return termina la función, no necesariamente todo el programa.
if False:
    def ejemplo():
        print("Antes")
        return 10
        print("Después")  # Nunca se ejecuta.

    print(ejemplo())
    print("Fin")
# Salida:
# Antes
# 10
# Fin

# ============================================================
# 7. SUMAR UNA LISTA Y CALCULAR SU MEDIA (TEMARIO)
# ============================================================
# Recibimos una lista como parámetro. El acumulador empieza en 0.
# El return va fuera del for para devolver el total, no solo el primer valor.
if False:
    def sumaLista(lista):
        suma = 0
        for x in lista:
            suma += x
        return suma

    ventas = [1, 2, 3, 4, 5]
    print("suma:", sumaLista(ventas))
    ventasTotales = sumaLista(ventas)
    print("ventas:", ventas)
    print("ventasTotales:", ventasTotales)
# Resultado:
# suma: 15
# ventas: [1, 2, 3, 4, 5]
# ventasTotales: 15
#
# Iteración | x | suma
# Inicial   | - | 0
# 1         | 1 | 1
# 2         | 2 | 3
# 3         | 3 | 6
# 4         | 4 | 10
# 5         | 5 | 15
#
# media reutiliza sumaLista en vez de volver a escribir el bucle.
if False:
    def sumaLista(lista):
        suma = 0
        for x in lista:
            suma += x
        return suma

    def media(lista):
        return sumaLista(lista) / len(lista)

    edades = [23, 46, 56, 72, 12, 34]
    print("edades:", edades)
    print("suma:", sumaLista(edades))
    print(f"media: {media(edades):.2f}")
# Suma: 243; media: 40.50.
# Se presupone una lista numérica no vacía, como en el temario.
# Si lista está vacía, la división da ZeroDivisionError.
#
# Ampliación: controlar una lista vacía con un resultado explícito.
if False:
    def sumaLista(lista):
        suma = 0
        for x in lista:
            suma += x
        return suma

    def media(lista):
        if not lista:
            return None
        return sumaLista(lista) / len(lista)

    resultado = media([])
    if resultado is None:
        print("No hay datos")
    else:
        print(resultado)
# None representa ausencia de media. No confundir None con 0:
# la media de [0,0] es 0.0, un resultado válido.

# ============================================================
# 8. RETURN CON BOOLEANOS Y CONDICIONES
# ============================================================
# Una función de validación puede devolver True o False.
if False:
    def puerto_valido(puerto):
        if 1 <= puerto <= 65535:
            return True
        else:
            return False

    print(puerto_valido(443))  # True
    print(puerto_valido(0))  # False
    print(puerto_valido(65535))  # True
    print(puerto_valido(65536))  # False
# La expresión encadenada equivale a puerto >= 1 and puerto <= 65535.
# Como la comparación ya devuelve bool, podemos simplificar:
if False:
    def puerto_valido(puerto):
        return 1 <= puerto <= 65535

    puerto = int(input("Puerto: "))
    if puerto_valido(puerto):
        print("Puerto válido")
    else:
        print("Puerto incorrecto")
# Se supone un puerto entero; input se convierte a int antes de llamar.
# La función devuelve un booleano reutilizable, no el texto "True".

# ============================================================
# 9. VALORES POR DEFECTO / PARÁMETROS OPCIONALES
# ============================================================
if False:
    def imprime_test(longitud=20, letra="-"):
        print(letra * longitud)

    imprime_test()
    imprime_test(10)
    imprime_test(15, "*")
    imprime_test(letra="+")
# Resultado:
# --------------------
# ----------
# ***************
# ++++++++++++++++++++
# Si no se indica un argumento, se utiliza su valor por defecto.
# En una llamada posicional, imprime_test(10) cambia longitud, no letra.
# Los parámetros posicionales obligatorios deben ir antes de los
# que tienen valor por defecto, por ejemplo def saludar(nombre, saludo="Hola").
if False:
    def saludar(nombre, saludo="Hola"):
        print(f"{saludo}, {nombre}")

    saludar("Ana")  # Hola, Ana
    saludar("Ana", "Buenos días")  # Buenos días, Ana

# ============================================================
# 10. IMPORTANCIA DEL ORDEN: CARGAR UN RECIBO
# ============================================================
# Adaptación del ejemplo del temario: devuelve el saldo actualizado,
# o conserva el original si hay una condición inválida.
if False:
    def carga_recibo(saldo, recibo):
        if recibo < 0:
            print("El recibo no puede ser negativo")
        elif saldo < recibo:
            print("Saldo inferior a recibo")
        else:
            saldo = saldo - recibo
        return saldo

    saldo_actual = 100
    recibo_luz = 45
    recibo_agua = 40
    saldo_actual = carga_recibo(saldo_actual, recibo_luz)
    print("Saldo tras luz:", saldo_actual)  # 55
    # Incorrecto: hemos intercambiado el saldo y el recibo.
    saldo_incorrecto = carga_recibo(recibo_agua, saldo_actual)
    print("Resultado incorrecto:", saldo_incorrecto)  # 40
    # Correcto: usamos los nombres de los parámetros.
    saldo_actual = carga_recibo(recibo=recibo_agua, saldo=saldo_actual)
    print("Saldo tras agua:", saldo_actual)  # 15
# El temario ilustra cómo una llamada incorrecta puede sobrescribir
# el saldo si reasignamos el resultado a saldo_actual.
# El ejemplo separa saldo_incorrecto para no perder el valor válido.
# Se mantiene la condición recibo < 0 del temario (cero permitido).

# ============================================================
# 11. VARIABLES LOCALES (AMPLIACIÓN)
# ============================================================
# Una variable creada dentro de una función es normalmente local:
# existe para esa llamada y no se puede consultar desde fuera por nombre.
if False:
    def calcular_total(precio, cantidad):
        total = precio * cantidad
        return total

    importe = calcular_total(12.5, 3)
    print(importe)  # 37.5
    # print(total) fuera de la función daría NameError.
# precio, cantidad y total son locales. importe está fuera.
# Para transportar el resultado usamos return y lo guardamos.
# Evita depender de variables globales innecesarias; pasa parámetros.

# ============================================================
# 12. MÓDULOS PROPIOS: SEPARAR EL PROGRAMA EN ARCHIVOS
# ============================================================
# Un módulo propio es un archivo .py que contiene código reutilizable.
# utiles.py puede contener las funciones sumaLista y media:
#
# ARCHIVO utiles.py (ver ejemplos/02_modulos_propios/utiles.py)
# def sumaLista(lista):
#     suma = 0
#     for x in lista:
#         suma += x
#     return suma
#
# def media(lista):
#     return sumaLista(lista) / len(lista)
#
# ARCHIVO main.py (misma carpeta):
# from utiles import sumaLista, media
# ventas = [1, 2, 3, 4, 5]
# ventasTotales = sumaLista(ventas)
# print("Lista ventas:", ventas)
# print("Suma Ventas:", ventasTotales)
# print("Media Ventas:", media(ventas))
#
# Ejecuta main.py: python3 main.py (Linux) o python main.py (Windows).
# Resultado:
# Lista ventas: [1, 2, 3, 4, 5]
# Suma Ventas: 15
# Media Ventas: 3.0
#
# Alternativa:
# import utiles
# print(utiles.sumaLista([1, 2, 3]))
# import utiles importa el módulo y exige su nombre antes de la función.
# from utiles import sumaLista permite llamar sumaLista directamente.
# No se escribe la extensión .py en import.
# Conserva ambos archivos juntos para que Python encuentre el módulo.
# Evita nombres como os.py o random.py que oculten módulos estándar.

# ============================================================
# 13. RETO ASIR: MONITOR MODULAR (AMPLIACIÓN)
# ============================================================
# Separar la lectura, la clasificación y el informe permite reutilizar
# y comprobar cada función de manera independiente.
if False:
    def leer_cpu():
        cpu = float(input("CPU (%): "))
        while cpu < 0 or cpu > 100:
            cpu = float(input("CPU entre 0 y 100: "))
        return cpu

    def estado_cpu(cpu):
        if cpu >= 90:
            return "Crítico"
        elif cpu >= 80:
            return "Alerta"
        return "Normal"

    def mostrar_informe(servidor, cpu):
        print(f"{servidor}: {cpu:.2f}% - {estado_cpu(cpu)}")

    nombre = input("Servidor: ")
    cpu = leer_cpu()
    mostrar_informe(nombre, cpu)
# Prueba: SRV01, 85 -> SRV01: 85.00% - Alerta.
# leer_cpu devuelve un dato, estado_cpu clasifica, mostrar_informe
# imprime. No hay medición real del hardware.
# La versión del reto en ejercicios-extra amplía a varios servidores.

# ============================================================
# 14. CHULETA Y ERRORES DE EXAMEN
# ============================================================
# def funcion():           define sin parámetros
# def funcion(a, b):       define con parámetros
# def funcion(a, b=0):     b tiene valor por defecto
# funcion(10, 5)           llamada posicional
# funcion(b=5, a=10)       llamada con nombre
# return valor             devuelve resultado y termina la función
# resultado = funcion()   guarda resultado de la llamada
# from utiles import media importa una función de un módulo propio
#
# Errores:
# - Definir la función y olvidar llamarla.
# - Olvidar los paréntesis, los dos puntos o la indentación.
# - Confundir print con return; una función sin return devuelve None.
# - Poner return dentro del bucle cuando necesitas procesar todos los datos.
# - Intercambiar argumentos posicionales.
# - No indicar argumentos obligatorios.
# - Intentar acceder a variables locales desde fuera.
# - Dividir entre cero al calcular una media.
#
# E07 contiene tres ejercicios numerados y siete adicionales:
# 1 servidor (nombre e IP), 2 estado Up/Down, 3 validar puerto,
# 4 validar 1-10, 5 solicitar número válido, 6 contraseña,
# 7 comprobar IP bloqueada, 8 separar puertos, 9 mostrar servicios,
# 10 mostrar servicios y puertos. Los adicionales se numeran aquí
# para facilitar la búsqueda; no son números originales de la web.
