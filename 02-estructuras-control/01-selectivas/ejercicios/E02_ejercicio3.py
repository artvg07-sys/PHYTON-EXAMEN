# EJERCICIO 3 — Acceso al sistema
# Objetivo: permitir acceso si edad >= 18 y saldo > 0.
edad = int(input("Edad: "))  # Número entero.
saldo = float(input("Saldo: "))  # Puede tener decimales.
# and exige que se cumplan los DOS requisitos.
if edad >= 18 and saldo > 0:
    print("Acceso permitido")
else:
    print("Acceso denegado")
# Pruebas: 20,100 -> permitido; 17,100 -> denegado;
# 20,0 -> denegado; 18,50 -> permitido.
