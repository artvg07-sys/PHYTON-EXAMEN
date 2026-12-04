# -*- coding: utf-8 -*-
# P02 — CONTROL DE CATÁLOGO DUMMYJSON
# Enunciado: https://angoies.github.io/zonaPython/practicas/practica_02/p02/
# Ejecutar sin red: python3 "ejercicios ango/ejercicios-P02.py" --local
# Ejecutar con API: python3 "ejercicios ango/ejercicios-P02.py"
# Pruebas sin red: python3 "ejercicios ango/ejercicios-P02.py" --test
# Para API: python -m pip install requests (preferiblemente en venv).
#
# ORIGINAL: funciones.py suministrado (comentado para poder estudiar el antes).
# import requests
# 
# # URL de la API
# URL_PRODUCTOS = "https://dummyjson.com/products"
# 
# def obtener_productos(limite=10, skip=10):
#     """Consulta DummyJSON y devuelve la lista 'products'.
# 
#     Propaga RequestException si falla HTTP o la conexión y ValueError si
#     la respuesta no contiene la estructura esperada.
#     """
#     if not isinstance(limite, int) or isinstance(limite, bool) or limite <= 0:
#         raise ValueError("El límite debe ser un entero positivo")
# 
#     respuesta = requests.get(
#         URL_PRODUCTOS,
#         params={"limit": limite, "skip": skip},
#         timeout=10,
#     )
#     respuesta.raise_for_status()  #  Si error (400 a 599), excepción HTTPError; si ok devuelve None.
#     datos = respuesta.json()
# 
#     if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
#         raise ValueError("Respuesta inesperada: falta la lista 'products'")
# 
#     return datos["products"]
# 
# def mostrar_productos(productos):
#     """Imprime un listado compacto sin alterar los datos."""
#     pass
#
# ORIGINAL: main.py suministrado, antes de integrar el menú.
# import funciones as f 
# from productos import LISTA_dummy, PRODUCTOS_EJEMPLO
# 
# 
# lista = f.obtener_productos() # usando la API
# # lista =  LISTA_dummy        # si no usa la API
# 
# print(lista)
# # f.mostrar_productos(lista)
# 
#
# productos.py suministra PRODUCTOS_EJEMPLO y LISTA_dummy. Se conservan
# sus datos en datos_productos.py, sin modificar los valores originales.
# La web muestra obtener_productos(limite=10) y el fichero descargable
# incluye skip=10. Conservo la firma del fichero inicial y valido skip.
# El apartado 7 no aparece en la página: no invento un requisito.
import sys
from datos_productos import PRODUCTOS_EJEMPLO, LISTA_dummy

URL_PRODUCTOS = "https://dummyjson.com/products"


# APARTADO 1 — CONEXIÓN API
# Antes: la petición ya estaba implementada. Después: mantengo GET, timeout,
# raise_for_status y json; importo requests solo si usamos API para poder
# estudiar con datos locales sin instalar dependencias.
def obtener_productos(limite=10, skip=10):
    if type(limite) is not int or limite <= 0:
        raise ValueError("El límite debe ser un entero positivo")
    if type(skip) is not int or skip < 0:
        raise ValueError("skip debe ser un entero no negativo")
    import requests
    respuesta = requests.get(URL_PRODUCTOS, params={"limit": limite, "skip": skip},
                             timeout=10)
    respuesta.raise_for_status()
    datos = respuesta.json()
    if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
        raise ValueError("Respuesta inesperada: falta la lista 'products'")
    return datos["products"]
# .json() transforma JSON a diccionarios y listas de Python.
# La función devuelve únicamente products, no total, skip o limit.


# APARTADO 2 — LISTAR PRODUCTOS
# Antes: mostrar_productos(productos) contenía pass.
# Después: comprueba lista vacía y recorre el catálogo.
# Motivo: f-strings formatean títulos, precios y cantidades sin modificar datos.
def mostrar_productos(productos):
    if not productos:
        print("No hay productos que mostrar.")
        return
    print(f"{'ID':<5}{'PRODUCTO':<32}{'CATEGORÍA':<18}{'PRECIO':>10}{'STOCK':>8}")
    for p in productos:
        print(f"{p['id']:<5}{p['title'][:31]:<32}{p['category'][:17]:<18}"
              f"{p['price']:>10.2f}{p['stock']:>8}")


# APARTADO 3 — BUSCAR Y FILTRAR
# Antes: las funciones no existían.
# Después: listas nuevas, normalización de texto y filtros combinados.
# Motivo: evitar modificar el catálogo; None significa filtro no aplicado.
def buscar_por_titulo(productos, texto):
    resultado = []
    texto = texto.strip().lower()
    for p in productos:
        if texto in p["title"].lower():
            resultado.append(p)
    return resultado


def filtrar_productos(productos, categoria=None, precio_max=None,
                      solo_disponibles=False):
    resultado = []
    for p in productos:
        if categoria is not None and p["category"].lower() != categoria.strip().lower():
            continue
        if precio_max is not None and p["price"] > precio_max:
            continue
        if solo_disponibles and p["stock"] <= 0:
            continue
        resultado.append(p)
    return resultado
# continue descarta el producto si falla cualquiera de los filtros activos.
# La lista nueva contiene referencias a productos, no copias profundas.
# Ejemplo: redes, <=100, disponibles -> Router.


# APARTADO 4 — ESTADÍSTICAS
# Antes: print(lista) mostraba todos los datos sin calcular nada.
# Después: un acumulador de precios, otro de stock, un diccionario contador
# por categoría y seguimiento del producto más caro.
def calcular_estadisticas(productos):
    total = len(productos)
    suma = 0
    unidades = 0
    mas_caro = None
    categorias = {}
    for p in productos:
        suma += p["price"]
        unidades += p["stock"]
        categoria = p["category"]
        categorias[categoria] = categorias.get(categoria, 0) + 1
        if mas_caro is None or p["price"] > mas_caro["price"]:
            mas_caro = p
    return {"total": total, "precio_medio": round(suma / total, 2) if total else 0.0,
            "mas_caro": mas_caro, "unidades_en_stock": unidades,
            "por_categoria": categorias}


def mostrar_estadisticas(productos):
    r = calcular_estadisticas(productos)
    print("Total:", r["total"])
    print(f"Precio medio: {r['precio_medio']:.2f}")
    print("Más caro:", r["mas_caro"]["title"] if r["mas_caro"] else "No disponible")
    print("Unidades en stock:", r["unidades_en_stock"])
    for categoria, cantidad in r["por_categoria"].items():
        print(f"{categoria}: {cantidad}")
# PRODUCTOS_EJEMPLO: 3 productos, media 100.00, Switch, 11 unidades,
# redes 2 y energia 1. Una lista vacía devuelve ceros, None y {}.


# APARTADO 5 — ESTRUCTURAS ANIDADAS
# Antes: reviews, tags y dimensions podían faltar, sin tratamiento.
# Después: get con valores por defecto y recorrido de las reseñas.
# Motivo: rating global no equivale a media de reviews; evitar KeyError
# y división por cero cuando no existen reseñas.
def analizar_reviews(producto):
    reviews = producto.get("reviews", [])
    suma = 0
    positivas = 0
    for review in reviews:
        rating = review["rating"]
        suma += rating
        if rating in (4, 5):
            positivas += 1
    return {"num_reviews": len(reviews),
            "media_reviews": round(suma / len(reviews), 2) if reviews else None,
            "positivas": positivas}


def mostrar_ficha(producto):
    print(f"{producto['title']} (ID {producto['id']})")
    print(f"Precio: {producto['price']:.2f} | Stock: {producto['stock']}")
    etiquetas = producto.get("tags", [])
    print("Etiquetas:", ", ".join(etiquetas) if etiquetas else "No disponibles")
    medidas = producto.get("dimensions", {})
    for clave in ("width", "height", "depth"):
        print(f"{clave}: {medidas.get(clave, 'No disponible')}")
    resumen = analizar_reviews(producto)
    print("Reseñas:", resumen["num_reviews"])
    media = resumen["media_reviews"]
    print("Media de reseñas:", f"{media:.2f}" if media is not None else "No disponible")
    print("Positivas:", resumen["positivas"])
# Router: 3 reseñas, media 4.00, 2 positivas. Switch: 0, None, 0.


# APARTADO 6 — ALERTAS
# Antes: no existía análisis de incidencias.
# Después: if/elif para stock, if independiente para valoración.
# Motivo: stock 0 no debe generar STOCK_BAJO, pero sí puede coincidir
# con VALORACION_BAJA. Cada alerta es un diccionario independiente.
def generar_alertas(productos, umbral=5):
    if umbral < 0:
        raise ValueError("El umbral no puede ser negativo")
    alertas = []
    for p in productos:
        base = {"id_producto": p["id"], "titulo": p["title"]}
        if p["stock"] == 0:
            alertas.append({**base, "tipo": "AGOTADO", "mensaje": "Sin existencias"})
        elif 0 < p["stock"] <= umbral:
            alertas.append({**base, "tipo": "STOCK_BAJO", "mensaje": "Pocas unidades"})
        if p["rating"] < 3.0:
            alertas.append({**base, "tipo": "VALORACION_BAJA", "mensaje": "Rating inferior a 3"})
    return alertas
# **base incorpora las dos claves comunes a un diccionario nuevo.
# Para nivel inicial también se pueden escribir las cuatro claves completas.
# Ejemplo: Router -> STOCK_BAJO + VALORACION_BAJA; Switch -> AGOTADO;
# UPS -> ninguna con umbral 5.


# APARTADO 8 — MENÚ PRINCIPAL
# Antes: main.py obtenía los datos e imprimía la lista, sin opciones.
# Después: menú repetitivo que delega en las funciones. La API solo se
# consulta al inicio, nunca desde las funciones de estadísticas o búsqueda.
def menu(productos):
    while True:
        print("\n=========== CENTRO DE CONTROL: DUMMYJSON ===========")
        print("1. Mostrar catálogo\n2. Buscar por título\n3. Filtrar")
        print("4. Mostrar estadísticas\n5. Consultar ficha detallada\n6. Mostrar alertas\n0. Salir")
        opcion = input("Selecciona una opción: ").strip()
        try:
            if opcion == "0":
                break
            elif opcion == "1":
                mostrar_productos(productos)
            elif opcion == "2":
                mostrar_productos(buscar_por_titulo(productos, input("Título: ")))
            elif opcion == "3":
                categoria = input("Categoría (vacío = todas): ").strip() or None
                precio = input("Precio máximo (vacío = sin límite): ").strip()
                precio_max = float(precio) if precio else None
                if precio_max is not None and precio_max < 0:
                    raise ValueError("El precio máximo no puede ser negativo")
                disponibles = input("Solo disponibles (s/n): ").strip().lower()
                if disponibles not in ("s", "n"):
                    raise ValueError("Responde s o n")
                mostrar_productos(filtrar_productos(productos, categoria, precio_max,
                                                    disponibles == "s"))
            elif opcion == "4":
                mostrar_estadisticas(productos)
            elif opcion == "5":
                identificador = int(input("ID: "))
                encontrado = None
                for p in productos:
                    if p["id"] == identificador:
                        encontrado = p
                        break
                if encontrado is None:
                    print("Producto no encontrado")
                else:
                    mostrar_ficha(encontrado)
            elif opcion == "6":
                umbral = input("Umbral (Enter = 5): ").strip()
                alertas = generar_alertas(productos, int(umbral) if umbral else 5)
                for a in alertas:
                    print(a["tipo"], a["titulo"], a["mensaje"])
                if not alertas:
                    print("No hay alertas")
            else:
                print("Opción desconocida")
        except ValueError as error:
            print("Error:", error)


# PRUEBAS LOCALES: no requieren API.
def probar():
    productos = PRODUCTOS_EJEMPLO
    r = calcular_estadisticas(productos)
    assert r["total"] == 3 and r["precio_medio"] == 100.0
    assert r["mas_caro"]["title"] == "Switch" and r["unidades_en_stock"] == 11
    assert r["por_categoria"] == {"redes": 2, "energia": 1}
    assert calcular_estadisticas([]) == {"total": 0, "precio_medio": 0.0,
        "mas_caro": None, "unidades_en_stock": 0, "por_categoria": {}}
    assert len(buscar_por_titulo(productos, "ROUTER")) == 1
    assert filtrar_productos(productos, "REDES", 100, True) == [productos[0]]
    assert analizar_reviews(productos[0]) == {"num_reviews": 3,
        "media_reviews": 4.0, "positivas": 2}
    assert analizar_reviews(productos[1])["media_reviews"] is None
    assert [a["tipo"] for a in generar_alertas(productos)] == [
        "STOCK_BAJO", "VALORACION_BAJA", "AGOTADO"]
    try:
        generar_alertas(productos, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Se esperaba ValueError")
    print("P02: comprobaciones correctas")


if __name__ == "__main__":
    if "--test" in sys.argv:
        probar()
    elif "--local" in sys.argv:
        menu(PRODUCTOS_EJEMPLO)
    elif "--dummy" in sys.argv:
        menu(LISTA_dummy)
    else:
        # Si requests no está instalado o la consulta falla, usar datos locales.
        try:
            import requests
        except ImportError:
            print("requests no está instalado; usando ejemplos locales")
            menu(PRODUCTOS_EJEMPLO)
        else:
            try:
                productos = obtener_productos()
            except (requests.RequestException, ValueError) as error:
                print(f"No se pudo consultar la API: {error}. Usando datos locales.")
                productos = PRODUCTOS_EJEMPLO
            menu(productos)
