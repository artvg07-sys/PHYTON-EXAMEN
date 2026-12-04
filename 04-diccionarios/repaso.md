# Autoevaluación — Diccionarios
[Volver al tema](../README.md)

1. ¿Qué símbolos delimitan un diccionario?
2. ¿Puede un diccionario tener dos claves iguales?
3. ¿Qué devuelve d.get("x", 0) si falta x?
4. ¿Qué error produce d["x"] si falta x?
5. ¿Qué devuelve "ssh" in {"ssh": 22}?
6. ¿Qué devuelve 22 in {"ssh": 22}?
7. ¿Qué obtiene for clave in d?
8. ¿Cómo recorrer claves y valores juntos?
9. ¿Qué sucede al asignar d["x"] = 2 si x ya existe?
10. ¿Qué devuelve update()?
11. ¿Se actualiza una vista keys() al añadir una clave?
12. ¿Cómo eliminar por clave y obtener el valor eliminado?

<details>
<summary>Soluciones razonadas</summary>

1. Llaves {}.
2. No; al repetir una clave se conserva el último valor.
3. 0; es el valor por defecto.
4. KeyError.
5. True; ssh es una clave.
6. False; 22 es un valor, no una clave.
7. Las claves.
8. for clave, valor in d.items():
9. Sustituye el valor existente.
10. None; modifica directamente el diccionario.
11. Sí, es una vista dinámica.
12. d.pop(clave); si falta, genera KeyError salvo que indiques defecto.

</details>
