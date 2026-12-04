# Ejemplos básicos independientes, sin pedir datos.
servidor = "SRV01"
puerto = 22
print(f"Servidor {servidor}, puerto {puerto}")  # f-string
print(type(puerto))  # int
print(servidor.lower())  # srv01, sin cambiar servidor
print(servidor.replace("01", "02"))  # SRV02
print(servidor[0], servidor[-1], len(servidor))  # S 1 5
print(servidor[:3], servidor[3:], servidor[::-1])  # SRV 01 10VRS
print("srv" in servidor.lower())  # True
print("192.168.1.10:" + str(puerto))  # Convertir para concatenar
print(bool("False"))  # True: cadena no vacía
print(10 / 3, 10 // 3, 10 % 3, 2 ** 3)  # División, cociente, resto, potencia
for caracter in servidor:  # Recorre los caracteres de izquierda a derecha.
    print(caracter)
