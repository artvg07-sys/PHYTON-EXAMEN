# RETO ASIR — Solicitar puertos hasta recibir 0, guardar válidos.
# 0 es centinela; los puertos aceptados por el ejercicio van de 1 a 65535.
# No se comprueba si están abiertos, solo el intervalo del entero.
def validar_puerto(puerto):
    if not 1 <= puerto <= 65535:
        raise ValueError("El puerto debe estar entre 1 y 65535")
    return puerto


puertos = []
while True:
    try:
        puerto = int(input("Puerto (0 para salir): "))
        if puerto == 0:
            break
        puertos.append(validar_puerto(puerto))
    except ValueError as error:
        print(f"Error: {error}")
    else:
        print("Puerto guardado")
print("Puertos válidos:", puertos)
# Prueba: hola, 70000, 22, 443, 0 -> [22, 443].
