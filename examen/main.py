# SIMULACRO — Programa principal (plantilla sin resolver).
# Ejecutar: python3 examen/main.py
# Ejercicio 8: conectar el menú a las funciones de funciones.py.
from copy import deepcopy
from listas import INCIDENCIAS
from funciones import (
    mostrar_incidencias, buscar_incidencia, filtrar_incidencias,
    calcular_resumen, contar_por_tecnico, cambiar_estado, nueva_incidencia,
)


def menu():
    # Copia de los datos iniciales: los cambios no son permanentes.
    incidencias = deepcopy(INCIDENCIAS)

    while True:
        print("\n=== GESTIÓN DE INCIDENCIAS ===")
        print("1. Mostrar incidencias")
        print("2. Buscar por ID")
        print("3. Filtrar incidencias")
        print("4. Mostrar resumen")
        print("5. Contar incidencias por técnico")
        print("6. Cambiar estado")
        print("7. Registrar incidencia")
        print("0. Salir")
        opcion = input("Opción: ").strip()

        # TODO: implementar cada opción llamando a las funciones.
        # TODO: capturar ValueError sin cerrar el menú.
        # Puedes utilizar if/elif/else o match/case.
        if opcion == "0":
            break
        else:
            print("Opción pendiente de implementar")


if __name__ == "__main__":
    menu()
