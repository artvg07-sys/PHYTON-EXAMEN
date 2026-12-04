# EJERCICIO 4 — Conversión e importe de compra
# Objetivo: leer precio y cantidad y calcular el importe.
# input devuelve str; float admite decimales e int permite contar unidades.
precio = float(input("Precio: "))
cantidad = int(input("Cantidad: "))
# Multiplicamos el precio de una unidad por las unidades.
importe = precio * cantidad
# .2f muestra exactamente dos decimales.
print(f"Importe total: {importe:.2f} euros")
# Prueba: 12.50 y 3 -> 37.50 euros. Usa punto decimal.
