# 07 · Funciones II: funciones propias
[Índice general](../README.md) · [Teoría completa](teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/05_intro_python_funciones_II/) · [E07](https://angoies.github.io/zonaPython/Bl.01/ejercicios/07_ejercicios_funciones/)

```python
def sumar(a, b=0):
    return a + b

resultado = sumar(10, 5)
print(resultado)  # 15
```

| Concepto | Uso |
|---|---|
| def | Definir función |
| nombre() | Invocar |
| Parámetro | Nombre que recibe información |
| Argumento | Valor concreto enviado |
| return | Devuelve valor y termina la llamada |
| Sin return | Devuelve None |
| b=0 | Valor por defecto |
| f(b=5,a=10) | Argumentos con nombre |
| from utiles import media | Importar función propia |

## Ejercicios E07
Los tres primeros están numerados en el temario; los siete restantes se numeran aquí siguiendo su orden.
1. [Información de servidor](ejercicios/E07_ejercicio1.py)
2. [Estado Up/Down](ejercicios/E07_ejercicio2.py)
3. [Validar puerto](ejercicios/E07_ejercicio3.py)
4. [Validar número 1-10](ejercicios/E07_ejercicio4.py)
5. [Solicitar número válido](ejercicios/E07_ejercicio5.py)
6. [Validar contraseña ficticia](ejercicios/E07_ejercicio6.py)
7. [Comprobar IP bloqueada](ejercicios/E07_ejercicio7.py)
8. [Convertir lista de puertos](ejercicios/E07_ejercicio8.py)
9. [Mostrar servicios](ejercicios/E07_ejercicio9.py)
10. [Mostrar servicios y puertos](ejercicios/E07_ejercicio10.py)

[Ejemplos de funciones](ejemplos/01_funciones.py) · [Módulos propios: main.py](ejemplos/02_modulos_propios/main.py) y [utiles.py](ejemplos/02_modulos_propios/utiles.py) · [Monitor ASIR](ejercicios-extra/01_monitor_funciones.py) · [Test resuelto](repaso.md)

La teoría sigue el temario, con ampliaciones de alcance local y validación. En E07.7 se corrige la IP con comas a la notación habitual con puntos.
