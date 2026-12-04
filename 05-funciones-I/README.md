# 06 · Funciones I: módulos y funciones existentes
[Índice general](../README.md) · [Teoría completa](teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/04_intro_python_funciones_I/)

El primer bloque de funciones trata el uso de módulos y las funciones de la biblioteca estándar. La creación de funciones propias con def y return corresponde a Funciones II.

| Función | Argumentos | Resultado |
|---|---|---|
| os.getcwd() | Ninguno | str: directorio de trabajo |
| os.mkdir(path) | Ruta obligatoria | None si crea; excepción si falla |
| os.listdir(path) | Ruta opcional | list de nombres |
| os.rename(src,dst) | Dos rutas obligatorias | None si renombra; excepción si falla |
| os.path.join(a,b) | Componentes | str: ruta construida (ampliación) |

```python
import os
directorio = os.getcwd()
for nombre in os.listdir(directorio):
    print(nombre)
```

Por posición: os.rename(origen, destino). Por nombre: os.rename(dst=destino, src=origen). No ejecutar ambos sobre el mismo origen sin restaurarlo. Practica únicamente con archivos propios.

## Ejercicios E06
1. [Directorio actual](ejercicios/E06_ejercicio1.py)
2. [Contenido de /tmp](ejercicios/E06_ejercicio2.py)
3. [Crear directorio](ejercicios/E06_ejercicio3.py)
4. [Renombrar informe](ejercicios/E06_ejercicio4.py)

[Ejemplo completo seguro](ejemplos/01_modulo_os.py) · [Reto inventario](ejercicios-extra/01_inventario_directorio.py) · [Test resuelto](repaso.md)

Los ejercicios conservan las rutas Linux del enunciado. El ejemplo completo utiliza una carpeta temporal privada y puede repetirse. Los métodos os.path y tempfile se incorporan como ampliación.
