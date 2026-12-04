# EJERCICIO 5 — Menú con match (Python 3.10+)
# Objetivo: seleccionar una opción y mostrar su mensaje.
# El menú solo simula acciones; no crea ni elimina usuarios reales.
print("1. Crear usuario")
print("2. Eliminar usuario")
print("3. Salir")
opcion = int(input("Selecciona una opción: "))
# match compara el valor con cada patrón.
match opcion:
    case 1:
        print("Creando usuario")
    case 2:
        print("Eliminando usuario")
    case 3:
        print("Saliendo del programa")
    case _:  # Cualquier entero que no coincida con los anteriores.
        print("Opción incorrecta")
# Pruebas: 1 -> creando; 2 -> eliminando; 3 -> saliendo; 8 -> incorrecta.
# Si se escribe texto no numérico, int genera ValueError.
