# 02 · Estructuras selectivas

**[Abrir la teoría completa, paso a paso, con ejemplos y resultados](teoria/README.md)**
[Volver al índice](../../README.md) | [Temario de referencia](https://angoies.github.io/zonaPython/Bl.01/02_intro_python_estructuras_selectivas/)

Una selectiva permite ejecutar instrucciones dependiendo de si una condición es verdadera o falsa. El signo : abre el bloque y la indentación determina qué instrucciones pertenecen a él. Utiliza cuatro espacios.

## 1. if simple
```python
edad = int(input("Edad: "))  # Convertir para comparar números
if edad >= 18:
    print("Puedes acceder")
print("Fin")  # Se ejecuta siempre
```
Si la edad es 15 solo aparece Fin. Si es 18 aparecen ambos mensajes. No es obligatorio escribir else.

## 2. if / else
```python
cpu = int(input("Uso de CPU: "))
if cpu >= 80:
    print("Alerta")
else:
    print("Normal")
```
Solo se ejecuta una de las dos alternativas. Else no lleva condición.

## 3. Condiciones compuestas
```python
edad = 20
saldo = 100
if edad >= 18 and saldo > 0:
    print("Permitido")
else:
    print("Denegado")
```
and exige ambas condiciones; or exige al menos una; not invierte. Los paréntesis ayudan a expresar agrupaciones. Por ejemplo, `(usuario_correcto and contrasena_correcta) or clave_recuperacion_correcta` representa dos vías de acceso en un ejemplo didáctico.

## 4. Condiciones anidadas
```python
activo = True
temperatura = 85
if activo:
    print("Encendido")
    if temperatura >= 80:
        print("Alerta")
    else:
        print("Temperatura correcta")
else:
    print("Apagado")
```
El if interior solo se evalúa si el servidor está activo. El else exterior se alinea con el if exterior; el interior con el if interior.

## 5. if / elif / else
```python
cpu = int(input("CPU: "))
if cpu >= 90:
    print("Crítico")
elif cpu >= 80:
    print("Alerta")
elif cpu >= 50:
    print("Moderado")
else:
    print("Normal")
```
Se comprueban de arriba abajo y se ejecuta la primera rama verdadera. Para umbrales inferiores, coloca el mayor primero: si cpu=95 y compruebas >=50 antes de >=90, nunca llegarás a crítico. Prueba los límites 49, 50, 79, 80, 89 y 90.

Dos if independientes pueden ejecutarse ambos:
```python
numero = 10
if numero > 5:
    print("Mayor que 5")
if numero > 8:
    print("Mayor que 8")
```
Si cambias el segundo if a elif, solo se imprime Mayor que 5.

## 6. match / case (Python 3.10+)
```python
opcion = int(input("Opción: "))
match opcion:
    case 1:
        print("Crear")
    case 2:
        print("Eliminar")
    case 3:
        print("Salir")
    case _:
        print("Opción incorrecta")
```
match examina un valor; case selecciona un patrón. El guion bajo funciona como alternativa por defecto. Si la opción se lee con input sin int, los case deben ser cadenas ("1", "2"...). No necesita break para impedir que se ejecuten otros case. Este menú no realiza cambios reales en el sistema.

## 7. Ejercicios E02 de las sesiones
1. [Mayoría de edad](ejercicios/E02_ejercicio1.py)
2. [Positivo, negativo o cero](ejercicios/E02_ejercicio2.py)
3. [Acceso con edad y saldo](ejercicios/E02_ejercicio3.py)
4. [Comparar dos números](ejercicios/E02_ejercicio4.py)
5. [Menú match](ejercicios/E02_ejercicio5.py)

[Ejemplo de selectivas](ejemplos/01_selectivas.py) · [Reto monitor CPU y RAM](ejercicios-extra/01_monitor_servidor.py)

## Errores típicos de examen
- Escribir = en lugar de == dentro de una condición.
- Confundir >= con > cuando se incluye el límite.
- Usar or cuando deben cumplirse todos los requisitos.
- Olvidar los dos puntos o la indentación.
- Comparar el texto de input con números sin convertirlo.
- Colocar una condición demasiado general antes de otra más específica en elif.
- Creer que un print fuera del if depende de la condición.

Los enunciados son versiones de lo trabajado en las sesiones, no transcripciones literales.
