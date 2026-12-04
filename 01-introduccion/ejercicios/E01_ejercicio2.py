# EJERCICIO 2 — Cadenas
# Objetivo: mostrar minúsculas, longitud, buscar python e invertir texto.
frase = "Python es divertido"
# lower devuelve una cadena nueva; no modifica frase.
print("Minúsculas:", frase.lower())
# len cuenta todos los caracteres, incluidos los espacios.
print("Longitud:", len(frase))
# Convertimos a minúsculas para buscar sin distinguir mayúsculas.
print("Contiene python:", "python" in frase.lower())
# El paso -1 recorre desde el final al principio.
print("Invertida:", frase[::-1])
# Resultado: python es divertido; 19; True; oditrevid se nohtyP.
