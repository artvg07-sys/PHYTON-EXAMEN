# SIMULACRO — Leer notas, clasificar, contar aprobados y calcular media.
# Supone notas numéricas entre 0 y 10, separadas por ; sin huecos.
lectura = input("Notas: ")
notas = [float(x) for x in lectura.split(";")]  # Convertir cada texto.
suma = 0  # Acumulador.
aprobados = 0  # Contador.
for nota in notas:
    suma += nota
    if nota >= 5:
        aprobados += 1
        print("Aprobado")
    else:
        print("Suspenso")
if notas:
    print(f"Media: {suma / len(notas):.2f}")
    print("Aprobados:", aprobados)
# Prueba: 4;6;8 -> 2 aprobados y media 6.00.
