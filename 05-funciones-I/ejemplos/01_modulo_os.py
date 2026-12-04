# Ejemplo completo y repetible: operaciones en una carpeta temporal propia.
import os
import tempfile
print("Directorio actual:", os.getcwd())
with tempfile.TemporaryDirectory() as laboratorio:
    carpeta = os.path.join(laboratorio, "bk")
    os.mkdir(carpeta)
    print("Contenido inicial:", os.listdir(carpeta))  # []
    origen = os.path.join(carpeta, "servidor.log")
    destino = os.path.join(carpeta, "servidor.log.old")
    # Preparar un archivo ficticio.
    with open(origen, "w", encoding="utf-8") as archivo:
        archivo.write("INFO: prueba\n")
    os.rename(origen, destino)
    print("Renombrado:", os.listdir(carpeta))
    os.rename(dst=origen, src=destino)
    print("Restaurado:", os.listdir(carpeta))
# El contexto temporal elimina únicamente los archivos de esta prueba.
