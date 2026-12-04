# 05 · Diccionarios
[Índice general](../README.md) · [Teoría completa en Python](teoria/teoria.py) · [Temario oficial](https://angoies.github.io/zonaPython/Bl.01/03_intro_python_datos_dict/)

Un diccionario almacena pares de clave y valor. Es mutable y las claves son únicas. Se accede mediante claves, no por posición.

| Necesidad | Sintaxis |
|---|---|
| Crear | d = {"nombre": "SRV01", "puerto": 22} |
| Consultar | d["nombre"] |
| Consultar con defecto | d.get("ram", "No disponible") |
| Añadir/modificar | d["puerto"] = 443 |
| Actualizar | d.update({"puerto": 443}) |
| Buscar clave | "puerto" in d |
| Buscar valor | 443 in d.values() |
| Claves | d.keys() |
| Valores | d.values() |
| Pares | d.items() |
| Eliminar y devolver | d.pop("puerto") |
| Eliminar | del d["puerto"] |
| Vaciar | d.clear() |
| Cantidad | len(d) |

```python
servidor = {"nombre": "SRV01", "ip": "192.168.1.10", "puerto": 22}
for clave, valor in servidor.items():
    print(f"{clave} => {valor}")
```

get evita KeyError si falta una clave. keys, values e items son vistas dinámicas. update modifica el diccionario y devuelve None. Los métodos de eliminación son ampliación práctica.

## Ejercicios E05
1. [Crear diccionario](ejercicios/E05_ejercicio1.py)
2. [Consultar elementos](ejercicios/E05_ejercicio2.py)
3. [Modificar y añadir](ejercicios/E05_ejercicio3.py)
4. [Buscar clave](ejercicios/E05_ejercicio4.py)
5. [Recorrer pares](ejercicios/E05_ejercicio5.py)
6. [Utilizar get](ejercicios/E05_ejercicio6.py)

[Ejemplos](ejemplos/01_diccionarios.py) · [Reto inventario](ejercicios-extra/01_inventario.py) · [Autoevaluación](repaso.md)

La teoría completa está en teoria/teoria.py: los bloques están desactivados para probarlos independientemente.
