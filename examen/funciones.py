# SIMULACRO — Completa las funciones sin cambiar sus firmas.
# Lee enunciado.md. Sustituye cada pass por tu solución.
from listas import ESTADOS, PRIORIDADES, TIPOS


def mostrar_incidencias(incidencias):
    # Ejercicio 1: mostrar cada incidencia y el nombre del técnico.
    # Si está vacía, mostrar "No hay incidencias".
    pass


def buscar_incidencia(incidencias, identificador):
    # Ejercicio 2: devolver el diccionario encontrado o None.
    pass


def filtrar_incidencias(incidencias, tipo=None, solo_abiertas=False):
    # Ejercicio 3: devolver una nueva lista aplicando los filtros.
    pass


def calcular_resumen(incidencias):
    # Ejercicio 4: devolver el diccionario de estadísticas del enunciado.
    pass


def contar_por_tecnico(incidencias):
    # Ejercicio 5: devolver diccionario nombre -> cantidad de incidencias.
    pass


def cambiar_estado(incidencias, identificador, nuevo_estado):
    # Ejercicio 6: validar y modificar; lanzar ValueError cuando proceda.
    pass


def nueva_incidencia(incidencias, identificador, equipo, tipo, prioridad,
                     nombre_tecnico, turno):
    # Ejercicio 7: validar y añadir una incidencia abierta, con 0 minutos.
    pass
