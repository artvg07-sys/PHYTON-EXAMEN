# EJERCICIO 4 — Acceso a una lista
# Objetivo: pedir posición y mostrar servicio; tratar dos excepciones.
servicios = ["ssh", "http", "https"]
try:
    posicion = int(input("Posición: "))
    servicio = servicios[posicion]
except ValueError:
    print("Debe introducir un número entero")
except IndexError:
    print("La posición no existe")
else:
    print(servicio)
# Pruebas: 0 -> ssh; 2 -> https; 3 -> error; hola -> error;
# -1 -> https (índice negativo válido).
