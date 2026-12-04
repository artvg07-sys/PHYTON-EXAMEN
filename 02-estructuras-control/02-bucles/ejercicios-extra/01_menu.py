# Reto: repetir un menú hasta seleccionar salir.
# No realiza operaciones reales sobre el sistema.
while True:
    print("\n1. Comprobar servidor")
    print("2. Mostrar usuarios")
    print("3. Salir")
    opcion = input("Selecciona una opción: ")
    # input devuelve texto; por eso los case también llevan comillas.
    match opcion:
        case "1":
            print("Comprobando servidor")
        case "2":
            print("Mostrando usuarios")
        case "3":
            print("Saliendo del programa")
            break  # Termina el while, no solamente el match.
        case _:
            print("Opción incorrecta")
# Prueba: 1,2,8,3 -> mensajes correspondientes y termina.
