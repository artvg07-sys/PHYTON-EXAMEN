# -*- coding: utf-8 -*-
# TEMA 5 — DICCIONARIOS EN PYTHON
# Referencia: https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_dict/
# Ejercicios: https://angoies.github.io/zonaPython/Bl.01/ejercicios/05_ejercicios/
#
# Cada bloque Python está protegido por if False para no ejecutar todos
# los ejemplos simultáneamente. Para probar uno, copia su código en otro
# archivo quitando los cuatro espacios iniciales comunes, o cambia su
# if False a if True. Algunos bloques ilustran errores intencionadamente.
# Las secciones 10 y 11 son ampliaciones orientadas a ASIR y al examen.

# ============================================================
# 1. QUÉ ES UN DICCIONARIO
# ============================================================
# Una lista almacena datos por posiciones. Un diccionario asocia cada
# valor a una clave significativa. Sirve para agrupar información
# relacionada, como los datos de un servidor, un usuario o un vehículo.

if False:
    servidor = ["SRV01", "192.168.1.10", 22, True]
    print(servidor[0])  # SRV01
    print(servidor[1])  # 192.168.1.10

# El inconveniente es tener que recordar el significado de cada posición.
# Con un diccionario podemos utilizar el nombre del dato.

if False:
    servidor = {
        "nombre": "SRV01",
        "ip": "192.168.1.10",
        "puerto": 22,
        "activo": True
    }
    print(servidor["nombre"])  # SRV01
    print(servidor["puerto"])  # 22

# Clave       | Valor        | Tipo del valor
# nombre      | SRV01        | str
# ip          | 192.168.1.10 | str
# puerto      | 22           | int
# activo      | True         | bool
#
# Cada entrada es un par clave: valor. Los dos puntos separan clave
# y valor; las comas separan entradas. Las llaves delimitan el diccionario.
# Los diccionarios son mutables y conservan el orden de inserción
# en Python 3.7+. Las claves son únicas; los valores pueden repetirse.
# No se accede por posición como en una lista.
#
# Ejemplo del temario: coche = {"marca": "Seat", "modelo": "Ateca",
# "color": "blanco", "kilometros": 125000}.
#
# Lista: tipo list, [], acceso por índice, mutable.
# Diccionario: tipo dict, {}, acceso por clave, mutable.

# ============================================================
# 2. CREAR UN DICCIONARIO Y MOSTRARLO
# ============================================================
if False:
    servidor = {
        "nombre": "SRV01",
        "ip": "192.168.1.10",
        "puerto": 22
    }
    print(servidor)
    print(type(servidor))

# Resultado:
# {'nombre': 'SRV01', 'ip': '192.168.1.10', 'puerto': 22}
# <class 'dict'>
#
# Sintaxis general: diccionario = {"clave1": "valor1", "clave2": "valor2"}

if False:
    usuarios = {}  # Diccionario vacío, no lista.
    print(type(usuarios))  # <class 'dict'>
    print(len(usuarios))  # 0

# ============================================================
# 3. ACCEDER A LOS VALORES MEDIANTE CORCHETES
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    print(servidor["nombre"])
    print(servidor["ip"])
    print(servidor["puerto"])

# Resultado:
# SRV01
# 192.168.1.10
# 22
#
# No usamos servidor[0] salvo que exista una clave entera 0.
# El nombre de la clave identifica el dato que queremos consultar.

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    print(f"El servidor {servidor['nombre']} utiliza el puerto {servidor['puerto']}")

# Resultado: El servidor SRV01 utiliza el puerto 22
# Las comillas simples internas no interfieren con las dobles externas.

# ============================================================
# 4. CONSULTAR CON GET()
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    print(servidor.get("nombre"))  # SRV01
    print(servidor.get("puerto"))  # 22

# Cuando la clave existe, diccionario[clave] y diccionario.get(clave)
# devuelven el mismo valor. La diferencia aparece cuando no existe.

if False:
    servidor = {"nombre": "SRV01"}
    print(servidor["sistema_operativo"])  # Error intencionado: KeyError

if False:
    servidor = {"nombre": "SRV01"}
    print(servidor.get("sistema_operativo"))  # None
    print(servidor.get("sistema_operativo", "No disponible"))
    print(servidor)  # No se ha añadido ninguna clave.

# Resultado:
# None
# No disponible
# {'nombre': 'SRV01'}
#
# get(clave, defecto) devuelve el valor por defecto solo si falta la
# clave. Si la clave existe y su valor es None, devuelve None.
# Usa corchetes cuando sabes que existe la clave y get() cuando
# quieres controlar la ausencia sin que el programa se detenga.

# ============================================================
# 5. RECORRER DICCIONARIOS CON FOR
# ============================================================
# 5.1. Recorrer directamente un diccionario: se obtienen claves.

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    for clave in servidor:
        print(clave)

# Resultado:
# nombre
# ip
# puerto

# 5.2. Recorrer claves y consultar sus valores.

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    for clave in servidor:
        print(f"{clave} => {servidor[clave]}")

# Resultado:
# nombre => SRV01
# ip => 192.168.1.10
# puerto => 22
#
# Iteración | clave  | servidor[clave]
# 1         | nombre | SRV01
# 2         | ip     | 192.168.1.10
# 3         | puerto | 22
#
# servidor[clave] usa el contenido de la variable clave.
# servidor["clave"] buscaría literalmente una clave llamada "clave".

# 5.3. items(): recorrer directamente pares de clave y valor.

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    for clave, valor in servidor.items():
        print(f"{clave} => {valor}")

# Misma salida. En cada iteración, Python asigna la clave a clave y el
# valor asociado a valor. No necesitamos consultar con corchetes.

# ============================================================
# 6. MODIFICAR VALORES
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    servidor["puerto"] = 443
    print(servidor)

# Resultado:
# {'nombre': 'SRV01', 'ip': '192.168.1.10', 'puerto': 443}
#
# Hemos sustituido el valor de una clave existente, no creado otra.
# Los diccionarios son mutables, igual que las listas.

# 6.1. Método update(): modificar uno o varios valores.

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    servidor.update({"puerto": 443})
    servidor.update({
        "ip": "192.168.1.20",
        "puerto": 8080
    })
    print(servidor)

# Resultado:
# {'nombre': 'SRV01', 'ip': '192.168.1.20', 'puerto': 8080}
#
# update recibe pares clave:valor y modifica directamente el diccionario.
# También añade claves que no existen. Devuelve None.
# ERROR: servidor = servidor.update(...) pierde la referencia y guarda None.

# ============================================================
# 7. AÑADIR NUEVAS CLAVES
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10"}
    servidor["puerto"] = 22
    servidor["activo"] = True
    print(servidor)

# Resultado:
# {'nombre': 'SRV01', 'ip': '192.168.1.10', 'puerto': 22, 'activo': True}
#
# Si la clave existe, la asignación modifica su valor.
# Si no existe, la asignación crea una nueva entrada.
# No se usa append(): es un método de listas.
# Una clave repetida no crea dos entradas: prevalece el último valor.

if False:
    puertos = {"ssh": 22, "ssh": 2222}
    print(puertos)  # {'ssh': 2222}

# ============================================================
# 8. BUSCAR CLAVES CON IN
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    clave = input("Introduce la clave que quieres consultar: ")
    if clave in servidor:
        print(f"Valor: {servidor[clave]}")
    else:
        print("La clave no existe")

# Pruebas:
# ip -> Valor: 192.168.1.10
# ram -> La clave no existe
#
# El operador in busca claves, NO valores.
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    print("nombre" in servidor)  # True
    print("SRV01" in servidor)   # False
    print("SRV01" in servidor.values())  # True
    print("ram" not in servidor)  # True

# ============================================================
# 9. KEYS(), VALUES() E ITEMS()
# ============================================================
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    print(servidor.keys())
    print(servidor.values())
    print(servidor.items())

# Resultado:
# dict_keys(['nombre', 'ip', 'puerto'])
# dict_values(['SRV01', '192.168.1.10', 22])
# dict_items([('nombre', 'SRV01'), ('ip', '192.168.1.10'), ('puerto', 22)])
#
# keys() obtiene las claves.
# values() obtiene los valores.
# items() obtiene pares (clave, valor).

if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    for clave in servidor.keys():
        print(clave)
    for valor in servidor.values():
        print(valor)
    for clave, valor in servidor.items():
        print(clave, "=>", valor)

# 9.1. Las vistas son dinámicas.
# El temario destaca que keys() y values() no devuelven copias.
# Si se modifica el diccionario, las vistas reflejan el cambio.

if False:
    servidor = {"nombre": "SRV01", "puerto": 22}
    claves = servidor.keys()
    valores = servidor.values()
    print(claves)
    print(valores)
    servidor["activo"] = True
    print(claves)
    print(valores)

# Resultado:
# dict_keys(['nombre', 'puerto'])
# dict_values(['SRV01', 22])
# dict_keys(['nombre', 'puerto', 'activo'])
# dict_values(['SRV01', 22, True])

# Si necesitamos una lista independiente, convertimos la vista.
if False:
    servidor = {"nombre": "SRV01", "puerto": 22}
    claves = list(servidor.keys())
    servidor["activo"] = True
    print(claves)  # ['nombre', 'puerto']
    print(servidor.keys())  # dict_keys(['nombre', 'puerto', 'activo'])

# ============================================================
# 10. ELIMINAR, CONTAR Y COMPROBAR DICCIONARIOS (AMPLIACIÓN)
# ============================================================
# Estos métodos complementan el temario y sirven para ejercicios de examen.
# pop(clave) elimina una entrada y devuelve el valor eliminado.
if False:
    servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
    eliminado = servidor.pop("puerto")
    print(eliminado)  # 22
    print(servidor)  # {'nombre': 'SRV01', 'ip': '192.168.1.10'}

# Si no existe la clave, pop(clave) provoca KeyError. Con un valor
# por defecto, pop(clave, defecto) devuelve ese valor si falta la clave.
if False:
    servidor = {"nombre": "SRV01"}
    print(servidor.pop("ram", "No disponible"))  # No disponible

# del elimina por clave, sin devolver el valor.
if False:
    servidor = {"nombre": "SRV01", "puerto": 22}
    if "puerto" in servidor:
        del servidor["puerto"]
    print(servidor)  # {'nombre': 'SRV01'}

# clear vacía el diccionario. len cuenta las entradas.
if False:
    servidor = {"nombre": "SRV01", "puerto": 22}
    print(len(servidor))  # 2
    servidor.clear()
    print(servidor)  # {}
    if not servidor:
        print("Diccionario vacío")

# Igual que con listas, un diccionario vacío se evalúa como False.
# No añadir ni eliminar claves mientras recorres directamente el mismo
# diccionario: cambiar su tamaño durante la iteración puede dar RuntimeError.

# ============================================================
# 11. RETO ASIR: INVENTARIO DE SERVIDORES (AMPLIACIÓN)
# ============================================================
# Un diccionario también puede almacenar como valor otro diccionario.
# Esto permite asociar cada nombre de servidor a sus datos.
# En este reto se piden datos manualmente, no se mide el hardware real.

if False:
    servidores = {}
    cantidad = int(input("Cantidad de servidores: "))
    for i in range(cantidad):
        nombre = input("Nombre: ")
        ip = input("IP: ")
        cpu = float(input("CPU (%): "))
        servidores[nombre] = {"ip": ip, "cpu": cpu}

    alertas = 0
    for nombre, datos in servidores.items():
        print(f"{nombre} - IP: {datos['ip']} - CPU: {datos['cpu']}%")
        if datos["cpu"] >= 80:
            print("ALERTA")
            alertas += 1
    print("Total de alertas:", alertas)

# Ejemplo:
# 2 servidores: SRV01, 192.168.1.10, 45; SRV02, 192.168.1.20, 85
# SRV01 - IP: 192.168.1.10 - CPU: 45.0%
# SRV02 - IP: 192.168.1.20 - CPU: 85.0%
# ALERTA
# Total de alertas: 1
#
# servidores[nombre] accede a los datos del servidor;
# datos["cpu"] accede al porcentaje dentro de ese diccionario.
# Cada nombre es una clave única. Si se repite, se sustituye la entrada.
# La versión ejecutable del reto comprueba los nombres y los límites.
#
# Los diccionarios son muy útiles para representar datos que luego
# podremos guardar en JSON. No son exactamente lo mismo que JSON:
# dict es un tipo de Python; JSON es un formato de intercambio.

# ============================================================
# 12. CHULETA PARA EL EXAMEN
# ============================================================
# d = {}                 crear diccionario vacío
# d["clave"]             consultar valor; KeyError si falta
# d.get("clave", 0)      consultar con valor por defecto
# d["clave"] = valor     añadir o modificar
# d.update({"a": 1})     actualizar varias entradas
# "clave" in d           comprobar si existe la clave
# valor in d.values()    buscar un valor
# d.keys()               vista de claves
# d.values()             vista de valores
# d.items()              vista de pares clave y valor
# for clave in d:        recorrer claves
# for clave, valor in d.items(): recorrer ambos
# len(d)                 número de entradas
# d.pop("clave")         eliminar y devolver valor
# del d["clave"]         eliminar por clave
# d.clear()              vaciar
#
# Errores habituales:
# - Confundir índices de listas con claves de diccionarios.
# - Buscar un valor con in directamente sobre el diccionario.
# - Olvidar que get() no crea la clave.
# - Escribir d = d.update(...) y guardar None.
# - Usar append() con un diccionario.
# - Olvidar comillas en una clave literal o poner comillas alrededor
#   de una variable que contiene la clave.
#
# ============================================================
# 13. EJERCICIOS E05
# ============================================================
# 1. Crear servidor con nombre, ip y puerto: E05_ejercicio1.py
# 2. Consultar nombre, edad y estado de usuario: E05_ejercicio2.py
# 3. Modificar edad y añadir email: E05_ejercicio3.py
# 4. Pedir clave y buscarla en equipo: E05_ejercicio4.py
# 5. Recorrer puertos con clave y valor: E05_ejercicio5.py
# 6. Consultar nombre y teléfono con get(): E05_ejercicio6.py
# Cada solución está comentada y contiene casos de prueba.
# Autoevaluación: ../repaso.md
