# Simulacro de examen — Gestión de incidencias informáticas

Examen de práctica no oficial, inspirado en la estructura de P01/P02 de Zona Python. Nivel 2º ASIR; duración orientativa 75 minutos; 10 puntos. Puedes consultar los apuntes. No necesitas instalar bibliotecas.

## Archivos y normas

- listas.py: datos iniciales y constantes. No alteres los datos iniciales para resolver las pruebas.
- funciones.py: completa los cuerpos de las siete funciones; conserva sus nombres, parámetros y valores por defecto.
- main.py: implementa el menú utilizando las funciones importadas. No dupliques su lógica.
- comprobar.py: pruebas automáticas de las funciones, independientes del menú.
- solucion/: no consultar hasta finalizar el intento.

Ejecutar desde la raíz: `python3 examen/main.py`. Comprobar: `python3 examen/comprobar.py`. En Windows utiliza python en lugar de python3 si es necesario.

## Ejercicio 1 — Mostrar incidencias (1 punto)

Completa `mostrar_incidencias(incidencias)`. Muestra una línea por incidencia con ID, equipo, tipo, prioridad, estado, minutos y nombre del técnico. Si la lista está vacía, imprime exactamente "No hay incidencias". No devuelve datos.

Ejemplo de una línea válida: `101 | SRV01 | red | 3 | abierta | 30 min | Ana`.

## Ejercicio 2 — Buscar por ID (1 punto)

`buscar_incidencia(incidencias, identificador)`: devuelve el diccionario correspondiente al identificador o None si no existe. No imprime. Prueba: 103 devuelve FW01; 999 devuelve None.

## Ejercicio 3 — Filtros opcionales (1,25 puntos)

`filtrar_incidencias(incidencias, tipo=None, solo_abiertas=False)`: devuelve una lista nueva con las coincidencias, en orden original. Si tipo es None no filtra por tipo; si solo_abiertas es True, incluye únicamente estado abierta. Combina los filtros cuando ambos están activos. No modifica la lista original. El tipo se recibe ya normalizado (minúsculas); un tipo inexistente devuelve una lista vacía. Pruebas: red -> IDs 101 y 103; hardware y solo abiertas -> 106; sin filtros -> seis incidencias.

## Ejercicio 4 — Estadísticas (1,5 puntos)

`calcular_resumen(incidencias)`: devuelve un diccionario con estas claves exactas:

| Clave | Resultado inicial |
|---|---:|
| total | 6 |
| abiertas | 4 |
| cerradas | 2 |
| criticas_abiertas | 2 |
| media_minutos_cerradas | 30.0 |
| porcentaje_cerradas | 33.33 |

Una incidencia crítica tiene prioridad 3. La media solo utiliza los minutos de las cerradas. Redondea media y porcentaje a dos decimales (round). Si no hay datos para dividir, devuelve 0.0. No imprime.

## Ejercicio 5 — Diccionarios anidados (1 punto)

`contar_por_tecnico(incidencias)`: devuelve un diccionario con el número de incidencias asignadas a cada técnico, contando abiertas y cerradas. Usa el nombre dentro del diccionario tecnico. Inicialmente: {"Ana": 2, "Luis": 2, "Marta": 2}. Si la lista está vacía, devuelve {}.

## Ejercicio 6 — Cambiar estado y excepciones (1,5 puntos)

`cambiar_estado(incidencias, identificador, nuevo_estado)`: comprueba que el ID sea positivo, que exista y que nuevo_estado pertenezca a ESTADOS. Si cualquier requisito falla, lanza ValueError con mensaje descriptivo. Si es correcto, modifica el estado del diccionario original. No modifica minutos ni imprime. Devuelve None. No cambies ningún dato si la validación falla.

Pruebas: 101, cerrada -> cambio correcto; 999, abierta -> ValueError; 101, error -> ValueError; -1, abierta -> ValueError.

## Ejercicio 7 — Registrar incidencia (1,25 puntos)

`nueva_incidencia(incidencias, identificador, equipo, tipo, prioridad, nombre_tecnico, turno)`: añade un diccionario a la lista con la misma estructura que los datos originales. Estado inicial abierta y minutos 0. Devuelve el diccionario añadido. Valida antes de añadir: ID positivo y no repetido; equipo, nombre_tecnico y turno no vacíos tras strip(); tipo en TIPOS; prioridad en PRIORIDADES. Si falla, raise ValueError. Los argumentos tipo y estado se suponen normalizados; equipo, nombre y turno se guardan sin espacios exteriores. Los argumentos ID y prioridad se reciben como enteros desde main.

Ejemplo válido: 107, PC07, red, 2, Ana, mañana.

## Ejercicio 8 — Integración en main.py (1,5 puntos)

Completa las opciones 1 a 7 y conserva la salida con 0. Cada opción debe llamar a su función correspondiente:

1. Mostrar todas.
2. Pedir ID entero; mostrar solo la encontrada (o informar de que no existe).
3. Pedir tipo (Enter = todos) y solo abiertas (s/n). Normalizar tipo y respuesta; si s/n no es válido, lanzar ValueError.
4. Mostrar todas las estadísticas del diccionario.
5. Mostrar cada técnico y su cantidad.
6. Pedir ID y nuevo estado; convertir y normalizar, llamar a cambiar_estado e informar de éxito.
7. Pedir los seis campos de la incidencia (la lista se pasa internamente); convertir ID y prioridad a int, normalizar tipo, registrar e informar de éxito.
0. Salir.

Captura ValueError para que una entrada incorrecta no cierre el menú. Muestra un aviso para opciones inexistentes. No guardes cambios en archivos.

## Corrección orientativa

Cada apartado puntúa por separado. Se valora funcionamiento, tratamiento de límites, uso correcto de funciones, separación entre archivos y claridad. comprobar.py verifica casos concretos, pero no sustituye la corrección del menú ni comprueba todos los posibles casos.

## Orden recomendado

Primero 1–3, después 4–5, después 6–7, finalmente main.py. Ejecuta las pruebas al terminar cada bloque. Reserva los últimos 10 minutos para probar entradas incorrectas y listas vacías.
