# Ejemplo de Excepciones II: validar antes de modificar.
sensores_pasillo = [
    {"id": 100, "estado": "up"},
    {"id": 200, "estado": "down"},
    {"id": 300, "estado": "down"},
]


def modifica_estado(sensores, id_sensor, nuevo_estado):
    if id_sensor <= 0:
        raise ValueError("El identificador debe ser positivo")
    if nuevo_estado not in ("up", "down"):
        raise ValueError("El estado debe ser 'up' o 'down'")
    for sensor in sensores:
        if sensor["id"] == id_sensor:
            sensor["estado"] = nuevo_estado
            return
    # Fuera del for: no se encontró ningún sensor.
    raise ValueError(f"No existe ningún sensor con id {id_sensor}")


if __name__ == "__main__":
    try:
        id_sensor = int(input("Id sensor (entero positivo): "))
        nuevo_estado = input("Nuevo estado [up|down]: ").strip().lower()
        modifica_estado(sensores_pasillo, id_sensor, nuevo_estado)
    except ValueError as error:
        print(f"Error: {error}")
    else:
        print("Estado modificado correctamente")
        print(sensores_pasillo)
# Pruebas: 200,up; -10,up; 100,error; 999,down; abc.
