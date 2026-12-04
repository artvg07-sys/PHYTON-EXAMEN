# -*- coding: utf-8 -*-
# TEMA 6 — FUNCIONES I: USO DE MÓDULOS Y FUNCIONES
# Temario: https://angoies.github.io/zonaPython/Bl.01/04_intro_python_funciones_I/
# Ejercicios E06: https://angoies.github.io/zonaPython/Bl.01/ejercicios/06_ejercicios_modulos/
#
# Cada ejemplo está protegido por if False para consultarlo sin ejecutar
# todos los bloques. Para probarlo, copia el bloque sin su indentación
# exterior o cambia su if False a if True. Algunos bloques crean archivos
# o carpetas; lee los comentarios y usa rutas de prueba.
# Funciones II (def, parámetros propios, return) será el siguiente tema.

# ============================================================
# 1. QUÉ ES UNA FUNCIÓN
# ============================================================
# Una función es un bloque reutilizable que realiza una tarea concreta.
# Ya hemos utilizado funciones incorporadas: print(), len(), int(),
# float(), type(), input(). No necesitan importación.
# Algunas reciben información; otras consultan el entorno directamente.
# Pueden devolver un resultado que guardamos en una variable, realizar
# una acción, o ambas cosas.
if False:
    print("SRV01")
    longitud = len("SRV01")  # Devuelve 5.
    puerto = int("22")       # Devuelve el entero 22.
    print(longitud, puerto)  # 5 22

# ============================================================
# 2. QUÉ ES UN MÓDULO Y CÓMO SE IMPORTA
# ============================================================
# Un módulo agrupa código reutilizable. Puede formar parte de la
# biblioteca estándar, ser de terceros o ser un módulo propio.
# os: sistema operativo; math: matemáticas; random: valores aleatorios;
# datetime: fechas y horas; json: datos JSON; socket: redes.
# Todos estos pertenecen a la biblioteca estándar.
#
# Sintaxis: import modulo
# Después: modulo.funcion(argumentos)
# El punto indica que buscamos la función dentro del módulo.
# Importar os no ejecuta todas sus funciones: solo las hace accesibles.
if False:
    import os
    print(os.getcwd())  # Consultar el directorio actual.
#
# Ampliación: ejemplo de otro módulo estándar.
if False:
    import math
    print(math.sqrt(25))  # 5.0
#
# Error frecuente: usar os.getcwd() sin importar os -> NameError.

# ============================================================
# 3. FUNCIÓN SIN PARÁMETROS: os.getcwd()
# ============================================================
# getcwd significa Get Current Working Directory.
# Devuelve una cadena con la ruta absoluta del directorio de trabajo.
# Equivalente a pwd en Linux/macOS o cd sin argumentos en Windows CMD.
if False:
    import os
    directorio_actual = os.getcwd()
    print(f"Directorio actual: {directorio_actual}")
    print(type(directorio_actual))  # <class 'str'>
    print(len(directorio_actual))
#
# Ejemplo de resultado: /home/usuario/PHYTON-EXAMEN
# En Windows podría ser C:\Users\usuario\PHYTON-EXAMEN.
# La ruta real depende del directorio de trabajo, no necesariamente
# del lugar donde está guardado el script.
# Los paréntesis vacíos son necesarios: os.getcwd es la función,
# os.getcwd() la invoca y devuelve el resultado.

# ============================================================
# 4. FUNCIÓN CON PARÁMETRO OBLIGATORIO: os.mkdir(path)
# ============================================================
# Parámetro: nombre que representa un dato que necesita una función.
# Argumento: valor concreto que pasamos al invocarla.
# path es el parámetro; "bk" es un argumento posible.
# mkdir crea un directorio. Equivalente a mkdir en la terminal.
# Este ejemplo crea una carpeta real en el directorio de trabajo.
# Utiliza una carpeta de prácticas donde "bk" no exista.
if False:
    import os
    carpeta_backup = "bk"
    resultado = os.mkdir(carpeta_backup)
    print(f"Directorio creado en: {carpeta_backup}")
    print(resultado)  # None, si se crea correctamente.
#
# mkdir no devuelve un código de salida 0/1 como se suele comprobar
# en Bash. Si funciona, devuelve None; si falla, lanza una excepción.
# FileExistsError: ya existe una entrada con ese nombre.
# PermissionError: faltan permisos de escritura.
# FileNotFoundError: algún directorio padre no existe.
# Una ruta relativa se interpreta respecto al directorio de trabajo.
# Una ruta absoluta indica la ubicación completa.
#
# Ejemplo del temario: /var/backups/diarios. No lo ejecutes sin
# comprobar permisos y existencia del directorio padre; para estudiar,
# utiliza un espacio propio, sin sudo.
#
# ERROR INTENCIONADO: os.mkdir() sin argumento -> TypeError.
if False:
    import os
    os.mkdir()
#
# Ampliación: construir rutas de manera portable.
if False:
    import os
    ruta = os.path.join("copias", "diarias")
    print(ruta)  # copias/diarias en Linux; copias\diarias en Windows.
# join construye el texto de la ruta, no crea ninguna carpeta.

# ============================================================
# 5. FUNCIÓN CON PARÁMETRO OPCIONAL: os.listdir(path)
# ============================================================
# listdir devuelve una lista de nombres de entradas del directorio.
# Puede incluir archivos y subdirectorios; no devuelve rutas absolutas
# ni garantiza un orden concreto. No recorre subdirectorios.
# Si no pasamos path, consulta el directorio de trabajo actual.
if False:
    import os
    elementos = os.listdir()
    print(elementos)
    print(type(elementos))  # <class 'list'>
    print(f"Total de entradas: {len(elementos)}")
#
# Ejemplo: ['README.md', '01-introduccion', '03-listas']
# El contenido real dependerá del directorio.
#
# Con un argumento explícito (Linux, /tmp debe existir):
if False:
    import os
    archivos = os.listdir("/tmp")
    for nombre in archivos:
        print(nombre)
#
# En Windows, /tmp no es una ruta temporal garantizada.
# tempfile.gettempdir() obtiene el directorio temporal del sistema.
if False:
    import os
    import tempfile
    ruta = tempfile.gettempdir()
    for nombre in os.listdir(ruta):
        print(nombre)
#
# ¿Por qué usamos for? listdir devuelve una lista, como las que ya
# estudiamos. Podemos recorrerla, consultar len o comprobar si está vacía.
if False:
    import os
    elementos = os.listdir(".")
    if elementos:
        for nombre in elementos:
            print(nombre)
    else:
        print("Directorio vacío")

# ============================================================
# 6. FUNCIÓN CON DOS PARÁMETROS OBLIGATORIOS: os.rename(src, dst)
# ============================================================
# src (source) es la ruta de origen y dst (destination) la de destino.
# rename renombra o mueve una entrada dentro de las posibilidades
# del sistema de archivos. Se parece a mv en Linux.
# El orden importa. No uses archivos de producción para practicar.
# El ejercicio presupone que /tmp/informe.txt existe y que el destino
# no existe. No creamos ni sobrescribimos archivos ajenos.
if False:
    import os
    origen = "/tmp/informe.txt"
    destino = "/tmp/informe.old"
    if os.path.isfile(origen) and not os.path.exists(destino):
        resultado = os.rename(origen, destino)
        print("Archivo renombrado correctamente")
        print(resultado)  # None.
    else:
        print("Comprueba origen y destino")
#
# Si falla, puede lanzar FileNotFoundError o PermissionError, entre
# otras excepciones. En Unix puede reemplazar un archivo de destino
# existente; en Windows puede producir FileExistsError. Por eso
# comprobamos el destino antes, en un entorno de prácticas.
# La comprobación no es una garantía contra modificaciones concurrentes.
# No se garantiza mover entre sistemas de archivos distintos.

# ============================================================
# 7. ARGUMENTOS POSICIONALES Y CON NOMBRE
# ============================================================
# Por posición: el primer argumento corresponde a src y el segundo a dst.
# Por nombre (keyword arguments): indicamos el nombre del parámetro.
# El orden entre argumentos con nombre no importa.
#
# Ejemplo seguro: creamos un archivo de prueba en una carpeta temporal
# privada. TemporaryDirectory elimina su contenido al terminar el with.
# open(..., "w") crea el archivo; write() escribe texto.
# with y archivos se usan aquí solo para preparar la demostración.
if False:
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as carpeta:
        origen = os.path.join(carpeta, "archivo.txt")
        destino = os.path.join(carpeta, "archivo_nuevo.txt")
        with open(origen, "w", encoding="utf-8") as archivo:
            archivo.write("Prueba")
        os.rename(origen, destino)  # Posicionales.
        print(os.listdir(carpeta))  # ['archivo_nuevo.txt']
        os.rename(dst=origen, src=destino)  # Con nombre, orden invertido.
        print(os.listdir(carpeta))  # ['archivo.txt']
#
# Estas dos formas son equivalentes si se pasan los mismos valores:
# os.rename(origen, destino)
# os.rename(dst=destino, src=origen)
# No ejecutes ambas seguidas para el mismo origen: tras la primera,
# el archivo ya no se encuentra en la ruta antigua.
#
# Un argumento obligatorio no se puede omitir; uno opcional tiene
# comportamiento predeterminado si no se indica.
# Ejemplos:
# os.getcwd()          -> ninguno
# os.mkdir("bk")       -> uno obligatorio
# os.listdir()        -> opcional omitido
# os.listdir("bk")    -> opcional indicado
# os.rename(a, b)      -> dos obligatorios

# ============================================================
# 8. EJEMPLO COMPLETO: DIRECTORIO, COPIAS Y RENOMBRADO
# ============================================================
# Adaptación segura del ejemplo del temario: utiliza una carpeta
# temporal privada, evitando conflictos al ejecutar más de una vez.
if False:
    import os
    import tempfile

    print(f"Directorio actual: {os.getcwd()}")
    with tempfile.TemporaryDirectory() as laboratorio:
        carpeta_backup = os.path.join(laboratorio, "bk")
        os.mkdir(carpeta_backup)
        print("Directorio de backup creado:", carpeta_backup)
        print("Directorio de trabajo:", os.listdir())
        print("Contenido del backup:", os.listdir(carpeta_backup))

        log_actual = os.path.join(carpeta_backup, "servidor.log")
        log_rotado = os.path.join(carpeta_backup, "servidor.log.old")
        # Creamos un archivo de ejemplo para que rename tenga un origen.
        with open(log_actual, "w", encoding="utf-8") as archivo:
            archivo.write("INFO: servidor de pruebas\n")

        os.rename(log_actual, log_rotado)
        print("Archivo renombrado:", os.listdir(carpeta_backup))
        os.rename(dst=log_actual, src=log_rotado)
        print("Restaurado:", os.listdir(carpeta_backup))
#
# Resultados de ejemplo:
# Contenido del backup: []
# Archivo renombrado: ['servidor.log.old']
# Restaurado: ['servidor.log']
# Los nombres de las rutas temporales varían en cada ejecución.
# No se modifica ningún log real.

# ============================================================
# 9. RESUMEN PARA EL EXAMEN
# ============================================================
# import os             -> importar el módulo estándar
# os.getcwd()           -> str; ruta de trabajo absoluta
# os.mkdir(path)        -> crea directorio; None o excepción
# os.listdir()          -> list; entradas del directorio actual
# os.listdir(path)      -> list; entradas del directorio indicado
# os.rename(src, dst)   -> renombra/mueve; None o excepción
# os.rename(dst=b, src=a) -> argumentos con nombre
#
# Ampliación:
# os.path.join(a, b)    -> construir ruta portable
# os.path.exists(path)  -> comprobar existencia (en condiciones normales)
# os.path.isfile(path)  -> comprobar si es archivo regular
# os.path.isdir(path)   -> comprobar si es directorio
# tempfile.gettempdir() -> ruta temporal del sistema
#
# Errores típicos:
# NameError: olvidar import os.
# TypeError: olvidar argumentos obligatorios o usar tipos incorrectos.
# FileExistsError: crear carpeta que ya existe.
# FileNotFoundError: ruta padre/origen inexistente.
# PermissionError: faltan permisos.
# No confundir None con fallo: mkdir y rename devuelven None si funcionan.
# No confundir os.listdir() (lista) y os.getcwd() (cadena).
# No asumir que listdir devuelve una lista ordenada.
# No intercambiar origen y destino de rename.
# No usar rutas de producción ni sudo para los ejemplos.

# ============================================================
# 10. EJERCICIOS E06 Y RETO
# ============================================================
# E06.1: mostrar directorio actual.
# E06.2: listar /tmp con un for.
# E06.3: pedir nombre y crear directorio dentro de /tmp.
# E06.4: renombrar /tmp/informe.txt como /tmp/informe.old.
# Los archivos ejecutables comprueban algunas condiciones previsibles
# para trabajar con seguridad. Las excepciones se estudiarán después.
# Reto: inventario de un directorio, con contador de archivos y carpetas.
# Siguiente tema: crear nuestras propias funciones.
