# EJERCICIO 6 — Utilizar get()
# Objetivo: consultar nombre y teléfono sin provocar KeyError.
persona = {"nombre": "Luis", "ciudad": "Cádiz"}
print(persona.get("nombre"))  # Existe: Luis.
print(persona.get("telefono", "No disponible"))  # No existe: texto por defecto.
# Resultado: Luis y No disponible, en líneas diferentes.
# get no añade la clave telefono al diccionario.
