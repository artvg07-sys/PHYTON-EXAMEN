# Repaso: solicitar servidor, temperatura y usuarios.
# Mostrar alerta si temperatura >= 80 o usuarios > 100.
servidor = input("Servidor: ")
temperatura = float(input("Temperatura: "))  # Puede tener decimales.
usuarios = int(input("Usuarios: "))  # Contamos personas, número entero.
print(f"Servidor: {servidor}")
if temperatura >= 80 or usuarios > 100:  # Una sola condición basta.
    print("ALERTA: Revisar servidor")
else:
    print("Servidor correcto")
# Prueba: SRV01, 75.5, 120 -> alerta; 75.5, 100 -> correcto.
