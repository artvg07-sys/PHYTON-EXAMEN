# Aplicación principal: importar funciones del archivo utiles.py.
from utiles import sumaLista, media

ventas = [1, 2, 3, 4, 5]
ventasTotales = sumaLista(ventas)
print("Lista ventas:", ventas)
print("Suma Ventas:", ventasTotales)
print("Media Ventas:", media(ventas))
# Ejecuta este archivo; utiles.py debe estar en la misma carpeta.
# Resultado: lista [1,2,3,4,5], suma 15, media 3.0.
