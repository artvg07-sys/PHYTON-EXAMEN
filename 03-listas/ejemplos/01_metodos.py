# Ejemplos: cada operación modifica la lista salvo las consultas.
usuarios = ["ana", "luis", "marta"]
usuarios.append("raquel")
usuarios.insert(1, "carlos")
print(usuarios)
eliminado = usuarios.pop()  # Elimina raquel y devuelve su nombre.
print(eliminado, usuarios)
if "luis" in usuarios:
    usuarios.remove("luis")  # Elimina por valor.
print(usuarios.count("ana"))  # 1.
usuarios.clear()
print(usuarios)  # []
edades = [34, 18, 55]
edades.sort()
print(edades)
edades.reverse()
print(edades)
