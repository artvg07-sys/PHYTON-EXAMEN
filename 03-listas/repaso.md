# Autoevaluación: listas
[Volver a listas](../README.md)

1. ¿Cuál es el índice del primer elemento?
2. ¿Qué devuelve [22,80,443][-1]?
3. ¿Qué devuelve len([22,80,443])?
4. ¿Qué devuelve [22,80,443,8080][1:3]?
5. ¿Qué resultado tiene bool([])?
6. ¿Qué diferencia hay entre append y insert?
7. ¿Qué devuelve pop() y qué cambia?
8. ¿Qué ocurre si index busca un valor inexistente?
9. ¿Qué devuelve edades.sort()?
10. ¿reverse ordena una lista?
11. ¿Qué devuelve "5;8".split(";")?
12. ¿Cómo convertir esa lista a enteros mediante comprensión?

<details>
<summary>Ver respuestas razonadas</summary>

1. 0. Los índices empiezan en cero.
2. 443, último elemento.
3. 3, cantidad.
4. [80,443]; fin excluido.
5. False.
6. append añade al final; insert añade en posición indicada.
7. Elimina y devuelve el último elemento.
8. ValueError; comprueba primero con in.
9. None; modifica la lista original.
10. No, solo invierte el orden actual.
11. ["5","8"], textos.
12. [int(x) for x in notas], si notas contiene los textos.

</details>
