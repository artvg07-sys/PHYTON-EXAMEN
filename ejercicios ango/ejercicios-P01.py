# -*- coding: utf-8 -*-
# P01 — CONSOLA DE INVENTARIO LINUX
# Enunciado: https://angoies.github.io/zonaPython/practicas/practica_01/p01/
# Ejecutar: python3 "ejercicios ango/ejercicios-P01.py"
# Pruebas sin menú: python3 "ejercicios ango/ejercicios-P01.py" --test
#
# PUNTO DE PARTIDA: servidores.py solo proporciona SERVIDORES y LISTAUNO.
# No contiene funciones, menú ni lógica de modificación. Conservo los datos
# iniciales completos abajo, sin alterar sus valores. El enunciado aporta
# las firmas de las funciones; implemento sus cuerpos y el programa principal.
# En una entrega modular se podría dejar esta lista en servidores.py e
# importarla. Aquí va integrada para estudiar desde un único archivo.


SERVIDORES = [
    {
        "id": 101, "nombre": "web-01", "ip": "192.0.2.10", "rol": "web",
        "estado": "encendido", "cpu": 42, "ram": 55,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 102, "nombre": "web-02", "ip": "192.0.2.11", "rol": "web",
        "estado": "encendido", "cpu": 91, "ram": 82,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 103, "nombre": "db-01", "ip": "192.0.2.20", "rol": "bd",
        "estado": "encendido", "cpu": 76, "ram": 94,
        "servicios": {"ssh": "activo", "mariadb": "activo"},
    },
    {
        "id": 104, "nombre": "db-02", "ip": "192.0.2.21", "rol": "bd",
        "estado": "apagado", "cpu": 22, "ram": 63,
        "servicios": {"ssh": "activo", "mariadb": "inactivo"},
    },
    {
        "id": 105, "nombre": "dns-01", "ip": "192.0.2.30", "rol": "dns",
        "estado": "encendido", "cpu": 18, "ram": 27,
        "servicios": {"ssh": "activo", "bind9": "activo"},
    },
    {
        "id": 106, "nombre": "backup-01", "ip": "192.0.2.40", "rol": "copias",
        "estado": "encendido", "cpu": 88, "ram": 92,
        "servicios": {"ssh": "activo", "rsync": "inactivo"},
    },
    {
        "id": 107, "nombre": "proxy-01", "ip": "192.0.2.50", "rol": "proxy",
        "estado": "apagado", "cpu": 39, "ram": 44,
        "servicios": {"ssh": "activo", "squid": "activo"},
    },
    {
        "id": 108, "nombre": "monitor-01", "ip": "192.0.2.60", "rol": "monitorizacion",
        "estado": "encendido", "cpu": 67, "ram": 72,
        "servicios": {"ssh": "inactivo", "prometheus": "activo"},
    },
]

LISTAUNO = [
    {
        "id": 101, "nombre": "web-01", "ip": "192.0.2.10", "rol": "web",
        "estado": "encendido", "cpu": 42, "ram": 55,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    }
]

import sys
from copy import deepcopy


# APARTADO 1 — MOSTRAR INVENTARIO
# Antes: únicamente la lista de diccionarios; firma mostrar_inventario(servidores).
# Después: recorrer el argumento recibido y construir una tabla con f-strings.
# Motivo: la misma función sirve para todo el inventario, una coincidencia
# o una lista vacía. No consulta la variable global SERVIDORES.
def mostrar_inventario(servidores):
    if not servidores:
        print("No hay servidores que mostrar")
        return
    print(f"{'ID':<5}{'NOMBRE':<15}{'ROL':<18}{'ESTADO':<12}{'CPU':>6}{'RAM':>6}")
    print("-" * 62)
    for servidor in servidores:
        cpu = f"{servidor['cpu']}%"
        ram = f"{servidor['ram']}%"
        print(f"{servidor['id']:<5}{servidor['nombre']:<15}"
              f"{servidor['rol']:<18}{servidor['estado']:<12}{cpu:>6}{ram:>6}")
# <15 alinea a la izquierda; >6 alinea a la derecha.
# Prueba: mostrar_inventario(LISTAUNO) muestra una fila; [] muestra aviso.


# APARTADO 2 — BÚSQUEDA
# Antes: firma buscar_por_id(servidores, identificador), sin cuerpo.
# Después: comparar ID en cada vuelta y devolver el diccionario encontrado.
# Motivo: return termina al encontrarlo; None indica ausencia.
def buscar_por_id(servidores, identificador):
    for servidor in servidores:
        if servidor["id"] == identificador:
            return servidor
    return None
# No poner return None dentro del for: abandonaría la búsqueda demasiado pronto.
# Para presentar uno: mostrar_inventario([encontrado]); si no, informar.


# APARTADO 3 — FILTRADO
# Antes: firmas filtrar_por_estado y filtrar_por_rol, sin implementación.
# Después: crear lista vacía y añadir las coincidencias.
# Motivo: no eliminar entradas del inventario original. Los elementos son
# referencias a los diccionarios originales, no copias independientes.
def filtrar_por_estado(servidores, estado):
    resultado = []
    for servidor in servidores:
        if servidor["estado"] == estado:
            resultado.append(servidor)
    return resultado


def filtrar_por_rol(servidores, rol):
    resultado = []
    for servidor in servidores:
        if servidor["rol"] == rol:
            resultado.append(servidor)
    return resultado
# Pruebas: web -> IDs 101 y 102; rol inexistente -> [].


# APARTADOS 4 Y 5 — ESTADÍSTICAS
# Antes: no se calculaba ninguna estadística.
# Primera ampliación (apartado 4): total, encendidos, apagados, disponibilidad.
# Segunda (apartado 5): sumar CPU/RAM solo de los encendidos y obtener medias.
# Motivo: separar cálculo de presentación y reutilizar el filtro por estado.
def calcular_resumen(servidores):
    total = len(servidores)
    activos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(activos)
    apagados = len(filtrar_por_estado(servidores, "apagado"))
    disponibilidad = encendidos / total * 100 if total else 0.0
    suma_cpu = 0
    suma_ram = 0
    for servidor in activos:
        suma_cpu += servidor["cpu"]
        suma_ram += servidor["ram"]
    cpu_media = suma_cpu / encendidos if encendidos else 0.0
    ram_media = suma_ram / encendidos if encendidos else 0.0
    return {"total": total, "encendidos": encendidos, "apagados": apagados,
            "disponibilidad": disponibilidad, "cpu_media": cpu_media,
            "ram_media": ram_media}


def mostrar_resumen(servidores):
    resumen = calcular_resumen(servidores)
    print("Total:", resumen["total"])
    print("Encendidos:", resumen["encendidos"])
    print("Apagados:", resumen["apagados"])
    print(f"Disponibilidad: {resumen['disponibilidad']:.2f}%")
    print(f"CPU media (encendidos): {resumen['cpu_media']:.2f}%")
    print(f"RAM media (encendidos): {resumen['ram_media']:.2f}%")
# Resultado original esperado: 8, 6, 2, 75.00%, 63.67%, 70.33%.
# Si no hay servidores o encendidos, las medias no calculables valen 0.0.


# APARTADO 6 — DICCIONARIOS ANIDADOS
# Antes: cada servidor ya contiene servicios, pero no se recorren.
# Después: items() para nombre/estado, values() para contar estados.
# Motivo: cada equipo puede tener servicios distintos; no fijar nombres.
def mostrar_servicios(servidor):
    print(f"Servicios de {servidor['nombre']}:")
    for nombre, estado in servidor["servicios"].items():
        print(f"  {nombre} => {estado}")


def mostrar_servicios_empresa(servidores):
    for servidor in servidores:
        mostrar_servicios(servidor)


def contar_servicios_inactivos(servidores):
    contador = 0
    for servidor in servidores:
        if servidor["estado"] == "encendido":
            for estado in servidor["servicios"].values():
                if estado == "inactivo":
                    contador += 1
    return contador
# Resultado inicial: 2; rsync de backup-01 y ssh de monitor-01.
# mariadb de db-02 no cuenta porque el equipo está apagado.


# APARTADO 7 — MODIFICAR ESTADOS
# Antes: solo datos iniciales. Después: localizar por ID, validar y modificar.
# Motivo: raise ValueError comunica un problema al menú sin duplicar lógica.
# No cambiar nada hasta haber comprobado todos los requisitos.
def cambiar_estado(servidores, identificador, nuevo_estado):
    if nuevo_estado not in ("encendido", "apagado"):
        raise ValueError("Estado de servidor no válido.")
    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID.")
    servidor["estado"] = nuevo_estado


def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    if nuevo_estado not in ("activo", "inactivo"):
        raise ValueError("Estado de servicio no válido.")
    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID.")
    if servidor["estado"] != "encendido":
        raise ValueError("El servidor debe estar encendido.")
    if nombre_servicio not in servidor["servicios"]:
        raise ValueError("No existe ese servicio en el servidor.")
    servidor["servicios"][nombre_servicio] = nuevo_estado
# Las modificaciones afectan al diccionario de la lista recibida.
# Son simulaciones: no se inicia ni detiene ningún servicio real.


# APARTADO 8 — MENÚ E INTEGRACIÓN
# Antes: no había programa interactivo. Después: while, opciones y try/except.
# Motivo: utilizar las funciones ya implementadas y recuperar el menú ante
# errores de conversión o validación. 0 finaliza el bucle.
def menu(servidores):
    while True:
        print("\n=== CONSOLA DE INVENTARIO LINUX ===")
        print("1. Ver inventario\n2. Buscar servidor por ID\n3. Filtrar por rol")
        print("4. Resumen de la infraestructura\n5. Ver servicios de un servidor")
        print("6. Cambiar estado de un servidor\n7. Cambiar estado de un servicio")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()
        try:
            if opcion == "0":
                print("Los cambios no se conservan al reiniciar.")
                break
            elif opcion == "1":
                mostrar_inventario(servidores)
            elif opcion == "2":
                encontrado = buscar_por_id(servidores, int(input("ID: ")))
                mostrar_inventario([encontrado] if encontrado is not None else [])
            elif opcion == "3":
                mostrar_inventario(filtrar_por_rol(servidores, input("Rol: ").strip().lower()))
            elif opcion == "4":
                mostrar_resumen(servidores)
                print("Servicios inactivos en encendidos:", contar_servicios_inactivos(servidores))
            elif opcion == "5":
                encontrado = buscar_por_id(servidores, int(input("ID: ")))
                if encontrado is None:
                    print("Servidor no encontrado")
                else:
                    mostrar_servicios(encontrado)
            elif opcion == "6":
                cambiar_estado(servidores, int(input("ID: ")),
                               input("Estado: ").strip().lower())
                print("Estado cambiado")
            elif opcion == "7":
                cambiar_servicio(servidores, int(input("ID: ")),
                                 input("Servicio: ").strip().lower(),
                                 input("Estado: ").strip().lower())
                print("Servicio cambiado")
            else:
                print("Opción desconocida")
        except ValueError as error:
            print("Error:", error)


# COMPROBACIONES AUTOMÁTICAS (ampliación de estudio)
def probar():
    datos = deepcopy(SERVIDORES)
    resumen = calcular_resumen(datos)
    assert resumen["total"] == 8 and resumen["encendidos"] == 6
    assert resumen["apagados"] == 2 and resumen["disponibilidad"] == 75.0
    assert round(resumen["cpu_media"], 2) == 63.67
    assert round(resumen["ram_media"], 2) == 70.33
    assert calcular_resumen([])["cpu_media"] == 0.0
    assert calcular_resumen(filtrar_por_estado(datos, "apagado"))["ram_media"] == 0.0
    assert buscar_por_id(datos, 999) is None
    assert len(filtrar_por_rol(datos, "web")) == 2
    assert contar_servicios_inactivos(datos) == 2
    cambiar_servicio(datos, 106, "rsync", "activo")
    assert contar_servicios_inactivos(datos) == 1
    for llamada in (
        lambda: cambiar_estado(datos, 999, "encendido"),
        lambda: cambiar_estado(datos, 101, "error"),
        lambda: cambiar_servicio(datos, 104, "mariadb", "activo"),
        lambda: cambiar_servicio(datos, 101, "no-existe", "activo"),
    ):
        try:
            llamada()
        except ValueError:
            pass
        else:
            raise AssertionError("Se esperaba ValueError")
    print("P01: comprobaciones correctas")


# Este bloque solo arranca al ejecutar directamente el archivo.
# deepcopy conserva los datos originales de referencia para las pruebas.
if __name__ == "__main__":
    if "--test" in sys.argv:
        probar()
    else:
        menu(deepcopy(SERVIDORES))
