# SOLUCIÓN — Consultar después de intentar el examen.
from listas import ESTADOS, PRIORIDADES, TIPOS


def mostrar_incidencias(incidencias):
    # Ejercicio 1: recorremos la lista y accedemos a cada diccionario.
    if not incidencias:
        print("No hay incidencias")
        return
    for i in incidencias:
        # tecnico es un diccionario dentro de otro.
        print(f"{i['id']} | {i['equipo']} | {i['tipo']} | {i['prioridad']} | "
              f"{i['estado']} | {i['minutos']} min | {i['tecnico']['nombre']}")


def buscar_incidencia(incidencias, identificador):
    # Ejercicio 2: return dentro del for cuando encontramos la coincidencia.
    for i in incidencias:
        if i["id"] == identificador:
            return i
    # Fuera del for: ya hemos buscado en toda la lista.
    return None


def filtrar_incidencias(incidencias, tipo=None, solo_abiertas=False):
    # Ejercicio 3: no modificamos la lista original.
    resultado = []
    for i in incidencias:
        if tipo is not None and i["tipo"] != tipo:
            continue
        if solo_abiertas and i["estado"] != "abierta":
            continue
        resultado.append(i)
    return resultado


def calcular_resumen(incidencias):
    # Ejercicio 4: los acumuladores se inicializan antes del bucle.
    abiertas = 0
    cerradas = 0
    criticas = 0
    suma_minutos = 0
    for i in incidencias:
        if i["estado"] == "abierta":
            abiertas += 1
            if i["prioridad"] == 3:
                criticas += 1
        elif i["estado"] == "cerrada":
            cerradas += 1
            suma_minutos += i["minutos"]

    total = len(incidencias)
    # Validamos denominadores para evitar ZeroDivisionError.
    media = round(suma_minutos / cerradas, 2) if cerradas else 0.0
    porcentaje = round(cerradas / total * 100, 2) if total else 0.0
    return {"total": total, "abiertas": abiertas, "cerradas": cerradas,
            "criticas_abiertas": criticas, "media_minutos_cerradas": media,
            "porcentaje_cerradas": porcentaje}


def contar_por_tecnico(incidencias):
    # Ejercicio 5: get devuelve 0 cuando el técnico aún no tiene entrada.
    resultado = {}
    for i in incidencias:
        nombre = i["tecnico"]["nombre"]
        resultado[nombre] = resultado.get(nombre, 0) + 1
    return resultado


def cambiar_estado(incidencias, identificador, nuevo_estado):
    # Ejercicio 6: comprobamos todo antes de modificar.
    if identificador <= 0:
        raise ValueError("El ID debe ser positivo")
    if nuevo_estado not in ESTADOS:
        raise ValueError("Estado incorrecto")
    incidencia = buscar_incidencia(incidencias, identificador)
    if incidencia is None:
        raise ValueError("Incidencia inexistente")
    # El diccionario devuelto es el mismo que se encuentra en la lista.
    incidencia["estado"] = nuevo_estado


def nueva_incidencia(incidencias, identificador, equipo, tipo, prioridad,
                     nombre_tecnico, turno):
    # Ejercicio 7: reutilizamos la función de búsqueda.
    if identificador <= 0 or buscar_incidencia(incidencias, identificador) is not None:
        raise ValueError("ID incorrecto o duplicado")
    if not equipo.strip() or not nombre_tecnico.strip() or not turno.strip():
        raise ValueError("Los campos de texto no pueden estar vacíos")
    if tipo not in TIPOS:
        raise ValueError("Tipo incorrecto")
    if prioridad not in PRIORIDADES:
        raise ValueError("Prioridad incorrecta")

    # Solo creamos y añadimos el diccionario después de validar.
    incidencia = {
        "id": identificador, "equipo": equipo.strip(), "tipo": tipo,
        "prioridad": prioridad, "estado": "abierta", "minutos": 0,
        "tecnico": {"nombre": nombre_tecnico.strip(), "turno": turno.strip()},
    }
    incidencias.append(incidencia)
    return incidencia
