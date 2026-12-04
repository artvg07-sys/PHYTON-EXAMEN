# SOLUCIÓN — Programa principal. Ejecutar python3 examen/solucion/main.py
# Añadimos la carpeta examen a la ruta de importación únicamente para
# compartir listas.py sin duplicar datos. pathlib y sys son estándar.
from pathlib import Path
import sys
from copy import deepcopy

sys.path.append(str(Path(__file__).resolve().parents[1]))
from listas import INCIDENCIAS
from funciones import (
    mostrar_incidencias, buscar_incidencia, filtrar_incidencias,
    calcular_resumen, contar_por_tecnico, cambiar_estado, nueva_incidencia,
)


def menu():
    incidencias = deepcopy(INCIDENCIAS)
    while True:
        print("\n=== GESTIÓN DE INCIDENCIAS ===")
        print("1. Mostrar incidencias\n2. Buscar por ID\n3. Filtrar incidencias")
        print("4. Mostrar resumen\n5. Contar incidencias por técnico")
        print("6. Cambiar estado\n7. Registrar incidencia\n0. Salir")
        opcion = input("Opción: ").strip()
        try:
            if opcion == "0":
                break
            elif opcion == "1":
                mostrar_incidencias(incidencias)
            elif opcion == "2":
                identificador = int(input("ID: "))
                encontrada = buscar_incidencia(incidencias, identificador)
                if encontrada is None:
                    print("Incidencia inexistente")
                else:
                    # La función de mostrar espera una lista, no un diccionario.
                    mostrar_incidencias([encontrada])
            elif opcion == "3":
                tipo = input("Tipo (Enter = todos): ").strip().lower() or None
                respuesta = input("Solo abiertas (s/n): ").strip().lower()
                if respuesta not in ("s", "n"):
                    raise ValueError("Responde s o n")
                mostrar_incidencias(filtrar_incidencias(incidencias, tipo, respuesta == "s"))
            elif opcion == "4":
                for clave, valor in calcular_resumen(incidencias).items():
                    print(f"{clave}: {valor}")
            elif opcion == "5":
                for nombre, cantidad in contar_por_tecnico(incidencias).items():
                    print(f"{nombre}: {cantidad}")
            elif opcion == "6":
                identificador = int(input("ID: "))
                estado = input("Estado: ").strip().lower()
                cambiar_estado(incidencias, identificador, estado)
                print("Estado cambiado correctamente")
            elif opcion == "7":
                identificador = int(input("ID: "))
                equipo = input("Equipo: ")
                tipo = input("Tipo: ").strip().lower()
                prioridad = int(input("Prioridad (1-3): "))
                nombre = input("Técnico: ")
                turno = input("Turno: ")
                nueva_incidencia(incidencias, identificador, equipo, tipo,
                                 prioridad, nombre, turno)
                print("Incidencia registrada")
            else:
                print("Opción incorrecta")
        except ValueError as error:
            # Captura errores automáticos de int y explícitos de raise.
            print(f"Error: {error}")


if __name__ == "__main__":
    menu()
