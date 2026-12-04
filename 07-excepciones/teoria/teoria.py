# -*- coding: utf-8 -*-
# TEMA 8 — EXCEPCIONES I Y II
# Referencias:
# https://angoies.github.io/zonaPython/Bl.01/06_intro_python_excepciones/
# https://angoies.github.io/zonaPython/Bl.01/06_intro_python_excepciones_II/
# https://angoies.github.io/zonaPython/Bl.01/ejercicios/08_ejercicios_excepciones/
#
# Cada if False protege un ejemplo independiente. Cambia a True solo
# el que quieras probar o copia su código quitando la indentación exterior.
# Algunos ejemplos ilustran errores intencionadamente.
#
# PARTE I — CAPTURAR EXCEPCIONES
# ============================================================
# 1. QUÉ ES UNA EXCEPCIÓN
# ============================================================
# Una excepción aparece durante la ejecución cuando una operación
# no puede completarse normalmente. No siempre es un fallo de diseño:
# el usuario puede escribir letras, faltar un archivo o no tener permisos.
# Sin un manejador, la excepción se propaga y normalmente el script
# termina con un traceback, que muestra las llamadas y el tipo de error.
if False:
    edad = int(input("Introduce tu edad: "))
    print(f"Tienes {edad} años")
# 19 -> Tienes 19 años.
# hola -> ValueError: invalid literal for int() with base 10: 'hola'
#
# ============================================================
# 2. TIPOS DE EXCEPCIONES
# ============================================================
# ValueError        int("hola"): valor no convertible.
# ZeroDivisionError 10 / 0: división por cero.
# IndexError        [22, 80][9]: índice fuera de rango.
# KeyError          {"ip": "10.0.0.1"}["ram"]: clave ausente.
# FileNotFoundError abrir un archivo inexistente o mkdir sin padre.
# FileExistsError   mkdir sobre una entrada existente.
# PermissionError   operación sin permisos suficientes.
# TypeError         "hola" + 10, o llamada sin argumentos obligatorios.
# NameError         usar un nombre no definido.
# Los dos últimos son ampliaciones para el examen.
#
# ============================================================
# 3. TRY Y EXCEPT
# ============================================================
# try contiene la operación que puede fallar. except especifica
# qué clase de excepción se captura y qué hacer en tal caso.
if False:
    try:
        edad = int(input("Introduce tu edad: "))
        print(f"Tienes {edad} años")
    except ValueError:
        print("Debes introducir un número entero")
    print("Fin del programa")
# Entrada 19: Tienes 19 años / Fin del programa.
# Entrada hola: Debes introducir un número entero / Fin del programa.
# Si falla int(), se abandona el resto del try. Se ejecuta el except
# coincidente y después se continúa fuera de la estructura.
# No se vuelve automáticamente a la instrucción que falló.
#
# ============================================================
# 4. VARIAS EXCEPCIONES
# ============================================================
if False:
    try:
        a = int(input("Primer número: "))
        b = int(input("Segundo número: "))
        resultado = a / b
        print(f"Resultado: {resultado}")
    except ValueError:
        print("Debes introducir números enteros")
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
# 10,2 -> 5.0; 10,0 -> aviso de división; hola -> aviso de conversión.
# Solo se ejecuta el primer manejador coincidente.
# Si dos errores necesitan el mismo tratamiento, se pueden agrupar.
if False:
    try:
        a = int(input("Primer número: "))
        b = int(input("Segundo número: "))
        print(a / b)
    except (ValueError, ZeroDivisionError):
        print("No se ha podido realizar la operación")
#
# ============================================================
# 5. EXCEPT ... AS ERROR
# ============================================================
if False:
    try:
        numero = int(input("Número: "))
        print(numero)
    except ValueError as error:
        print("No has introducido un número correcto")
        print(f"Detalle del error: {error}")
# hola -> mensaje propio y detalle de Python.
# as error da un nombre al objeto excepción dentro del manejador.
#
# ============================================================
# 6. EXCEPTION: CAPTURA GENÉRICA
# ============================================================
if False:
    try:
        numero = int(input("Número: "))
        print(100 / numero)
    except ValueError:
        print("El valor debe ser un entero")
    except ZeroDivisionError:
        print("No puedes dividir entre cero")
    except Exception as error:
        print(f"Error no previsto: {error}")
# Exception captura la mayoría de excepciones normales, no todas las
# derivadas de BaseException (por ejemplo, KeyboardInterrupt).
# Coloca primero los tipos concretos; el genérico, al final.
# Evita except: sin tipo: capturaría incluso interrupciones del usuario.
#
# ============================================================
# 7. ELSE Y FINALLY
# ============================================================
# else se ejecuta si el try termina normalmente sin excepción.
# finally se ejecuta al salir de la estructura, tanto si el try
# funciona como si aparece una excepción, incluso si se propaga.
if False:
    try:
        numero = int(input("Número: "))
    except ValueError:
        print("Valor incorrecto")
    else:
        print(f"Número correcto: {numero}")
    finally:
        print("Fin del intento")
    print("Programa terminado")
# 8 -> Número correcto: 8 / Fin del intento / Programa terminado.
# hola -> Valor incorrecto / Fin del intento / Programa terminado.
# else permite separar operaciones posteriores de la que se protege.
# finally se utiliza para limpieza y liberación de recursos.
# No es necesario utilizar los cuatro bloques en todos los programas.
# Evita return dentro de finally: puede ocultar excepciones.
#
# ============================================================
# 8. EXCEPCIONES CON OS.MKDIR
# ============================================================
# mkdir devuelve None cuando crea la carpeta; no es un código de error.
# Si no puede crearla, lanza una excepción. Prueba en una carpeta propia.
if False:
    import os
    ruta = input("Directorio de pruebas a crear: ")
    try:
        os.mkdir(ruta)
    except FileExistsError:
        print("El directorio ya existe")
    except PermissionError:
        print("No tiene permisos para crear el directorio")
    except FileNotFoundError:
        print("Algún directorio intermedio no existe")
    except Exception as error:
        print(f"Error no previsto: {error}")
    else:
        print("Directorio creado correctamente")
    finally:
        print("Fin del intento de creación")
# Primera ejecución con carpeta nueva -> creado correctamente.
# Segunda ejecución con la misma ruta -> el directorio ya existe.
# Una ruta bajo /root sin permisos puede generar PermissionError.
# No se necesita sudo para estudiar; usar rutas propias de prueba.
#
# ============================================================
# 9. LISTAS Y DICCIONARIOS
# ============================================================
if False:
    puertos = [22, 80, 443]
    try:
        posicion = int(input("Posición: "))
        print(puertos[posicion])
    except ValueError:
        print("Debe introducir un número")
    except IndexError:
        print("La posición no existe")
# 1 -> 80; 3 -> posición inexistente; hola -> número incorrecto.
# -1 -> 443: los índices negativos válidos son admitidos por Python.
if False:
    servidor = {"nombre": "web01", "ip": "192.168.1.20"}
    clave = input("Clave: ")
    try:
        print(servidor[clave])
    except KeyError:
        print("La clave no existe")
# ip -> 192.168.1.20; puerto -> La clave no existe.
# Si solo necesitas consultar un dato opcional, get es más sencillo:
if False:
    servidor = {"nombre": "web01", "ip": "192.168.1.20"}
    print(servidor.get("puerto", "No disponible"))
    if "puerto" in servidor:
        print(servidor["puerto"])
# No todo necesita try. Limita el bloque protegido a las operaciones
# cuyo fallo realmente quieres gestionar.
#
# ============================================================
# 10. REPETIR UNA ENTRADA INCORRECTA (AMPLIACIÓN)
# ============================================================
if False:
    while True:
        try:
            numero = int(input("Número entero: "))
        except ValueError:
            print("Debe introducir un número entero")
        else:
            break
    print(f"Número válido: {numero}")
# hola, 7 -> aviso, vuelve a solicitar y finalmente muestra 7.
# try/except no repite por sí solo: while es quien permite reintentar.
#
# PARTE II — LANZAR EXCEPCIONES CON RAISE
# ============================================================
# 11. RAISE
# ============================================================
# Python lanza excepciones automáticamente, pero podemos lanzar una
# nosotros cuando un valor es válido para Python y no para la aplicación.
# Sintaxis: raise TipoDeExcepcion("Mensaje descriptivo").
if False:
    edad = -5
    if edad < 0:
        raise ValueError("La edad no puede ser negativa")
# Si nadie captura la excepción, el programa termina con traceback.
# raise no es print: interrumpe el flujo y busca un manejador.
#
# ============================================================
# 12. FUNCIONES, RETURN Y RAISE
# ============================================================
if False:
    def validar_puerto(puerto):
        if not 1 <= puerto <= 65535:
            raise ValueError("Puerto fuera del intervalo 1-65535")
        return puerto

    try:
        puerto = validar_puerto(int(input("Puerto: ")))
    except ValueError as error:
        print(f"Error: {error}")
    else:
        print(f"Puerto válido: {puerto}")
# 443 -> Puerto válido: 443; 70000 -> mensaje de intervalo;
# hola -> mensaje de conversión. El mismo except captura los dos.
# return termina la función normalmente y entrega un valor (o None).
# raise termina el flujo normal y comunica un problema al llamador.
# Una función puede validar y lanzar, y el programa principal decidir
# si muestra un aviso, reintenta o finaliza.
#
# ============================================================
# 13. EJEMPLO DEL TEMARIO: CAMBIAR ESTADO DE UN SENSOR
# ============================================================
# Datos: lista de diccionarios; estados permitidos up y down.
# Requisitos: ID positivo, estado permitido, sensor existente.
# Antes de modificar, se validan todos los requisitos.
if False:
    sensores_pasillo = [
        {"id": 100, "estado": "up"},
        {"id": 200, "estado": "down"},
        {"id": 300, "estado": "down"},
    ]

    def modifica_estado(sensores, id_sensor, nuevo_estado):
        if id_sensor <= 0:
            raise ValueError("El identificador debe ser positivo")
        if nuevo_estado not in ("up", "down"):
            raise ValueError("El estado debe ser 'up' o 'down'")
        for sensor in sensores:
            if sensor["id"] == id_sensor:
                sensor["estado"] = nuevo_estado
                return
        raise ValueError(f"No existe ningún sensor con id {id_sensor}")

    try:
        id_sensor = int(input("Id sensor (entero positivo): "))
        nuevo_estado = input("Nuevo estado [up|down]: ").strip().lower()
        modifica_estado(sensores_pasillo, id_sensor, nuevo_estado)
    except ValueError as error:
        print(f"Error: {error}")
    else:
        print("Estado modificado correctamente")
        print(sensores_pasillo)
# Pruebas independientes:
# 200,up -> éxito; el sensor 200 pasa de down a up.
# -10,up -> ID debe ser positivo.
# 100,error -> estado no permitido.
# 999,down -> sensor inexistente.
# abc -> ValueError automático de int(), sin llegar a la función.
# return dentro del for es correcto aquí: al localizar el sensor ya
# hemos terminado. El raise final está fuera del bucle: solo se ejecuta
# si hemos comprobado todos los sensores y ninguno coincide.
#
# ============================================================
# 14. PROPAGACIÓN DE EXCEPCIONES
# ============================================================
if False:
    def ejemplo():
        print("Inicio de la función")
        raise ValueError("Se ha producido un error")
        print("Fin de la función")  # Nunca se ejecuta.

    try:
        ejemplo()
    except ValueError as error:
        print(f"Excepción capturada: {error}")
    print("El programa continúa")
# Salida: Inicio de la función / Excepción capturada: Se ha producido
# un error / El programa continúa.
# El raise interrumpe la función. La excepción regresa al llamador;
# si este no la captura, continúa propagándose hacia niveles superiores.
#
# ============================================================
# 15. CONEXIÓN CON LAS PRÁCTICAS P01 Y P02
# ============================================================
# P01: cambiar_estado y cambiar_servicio validan estados e ID mediante
# raise ValueError. El menú captura el error para seguir funcionando.
# P02: validar el límite de la API y el umbral de stock; capturar
# problemas de conversión en el menú. Un fallo HTTP se trata aparte.
# Las prácticas contienen ejemplos completos y ejecutables.
#
# ============================================================
# 16. CHULETA Y ERRORES DE EXAMEN
# ============================================================
# try: operación que puede fallar
# except ValueError: tratar un valor incorrecto
# except ValueError as error: consultar el mensaje
# except (ValueError, IndexError): agrupar excepciones
# else: se ejecuta si try termina normalmente
# finally: limpieza al salir de la estructura
# raise ValueError("Mensaje"): lanzar una excepción explícita
#
# Errores habituales:
# - Capturar Exception antes de los tipos concretos.
# - Usar except: y ocultar problemas inesperados.
# - Suponer que try/except vuelve a intentar automáticamente.
# - Usar una variable cuya asignación falló en el try.
# - Poner un mensaje de éxito después del except en vez de en else.
# - Confundir print, return y raise.
# - Modificar los datos antes de validar todos los requisitos.
# - Poner raise de búsqueda fallida dentro del for.
# - Utilizar un try demasiado grande para operaciones no relacionadas.
#
# E08: 1 conversión, 2 división, 3 mkdir, 4 listas, 5 diccionarios.
# Ejemplo adicional: modifica_estado de sensores (Excepciones II).
# Reto: solicitar y validar puertos repetidamente, con funciones.
