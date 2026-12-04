# EJERCICIO 2 — Modificar usuarios
# Objetivo: sustituir ana por alfredo, añadir raquel e insertar carlos.
usuarios = ["ana", "luis", "marta"]
usuarios[0] = "alfredo"  # Reemplazar, no añadir.
usuarios.append("raquel")  # Al final.
usuarios.insert(1, "carlos")  # Desplaza los elementos desde índice 1.
print(usuarios)
# Resultado: ['alfredo', 'carlos', 'luis', 'marta', 'raquel'].
