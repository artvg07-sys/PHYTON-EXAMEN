# EJERCICIO 1 — Mayor de edad
# Objetivo: pedir edad e indicar si tiene al menos 18 años.
# Idea: convertir la entrada a entero y comparar con el límite.
edad = int(input("Edad: "))
if edad >= 18:  # Incluye exactamente 18.
    print("Es mayor de edad")
else:  # Cualquier edad inferior al límite.
    print("Es menor de edad")
# Pruebas: 20 -> mayor; 15 -> menor; 18 -> mayor.
