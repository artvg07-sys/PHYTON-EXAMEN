# EJERCICIO 5 — Edad aproximada
# Objetivo: solicitar nombre y año de nacimiento y calcular edad.
nombre = input("Introduce tu nombre: ")  # El nombre sigue siendo str.
nacimiento = int(input("Año de nacimiento: "))  # Entero para restar.
# Usamos 2026 como referencia del ejercicio de nuestras sesiones.
edad = 2026 - nacimiento
# La f-string introduce los valores dentro del mensaje.
print(f"{nombre}, tienes aproximadamente {edad} años.")
# Prueba: Ana y 2006 -> 20 años. No comprueba el cumpleaños.
