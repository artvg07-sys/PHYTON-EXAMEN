# EJERCICIO 2 — División
# Objetivo: dividir dos enteros, controlando conversión y divisor cero.
try:
    a = int(input("Dividendo: "))
    b = int(input("Divisor: "))
    resultado = a / b
except ValueError:
    print("Debe introducir números enteros")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
else:
    print("Resultado:", resultado)
# Pruebas: 10,2 -> 5.0; 10,0 -> error de división; hola -> error de valor.
