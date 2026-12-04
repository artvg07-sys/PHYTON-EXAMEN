# Ejemplo ejecutable: repetir hasta obtener un entero.
while True:
    try:
        numero = int(input("Número entero: "))
    except ValueError as error:
        print(f"Valor incorrecto: {error}")
    else:
        print("Número correcto:", numero)
        break
    finally:
        print("Fin del intento")
# Prueba: hola, 7 -> un error, un éxito y dos mensajes de fin del intento.
