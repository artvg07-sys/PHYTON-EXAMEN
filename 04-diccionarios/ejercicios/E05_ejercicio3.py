# EJERCICIO 3 — Modificar y añadir información
# Objetivo: cambiar la edad a 22 y añadir una dirección de correo de ejemplo.
usuario = {"nombre": "Ana", "edad": 21, "activo": True}
usuario["edad"] = 22  # La clave existe: modifica.
usuario["email"] = "ana@example.com"  # No existe: añade.
print(usuario)
# Resultado: {'nombre': 'Ana', 'edad': 22, 'activo': True, 'email': 'ana@example.com'}
