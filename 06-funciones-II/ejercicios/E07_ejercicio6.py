# EJERCICIO ADICIONAL 6 — Validar una contraseña
# Objetivo: mínimo 10 caracteres y que no incluya el login.
# Es una regla didáctica, no un sistema real de autenticación.
def clave_correcta(login, password):
    if len(password) < 10 or login in password:
        return False
    return True


login = input("Login de prueba: ")
password = input("Contraseña ficticia: ")
print(clave_correcta(login, password))
# Pruebas: ana, corta -> False; ana, ana123456789 -> False;
# ana, Ejemplo2026! -> True. La búsqueda distingue mayúsculas.
# No introduzcas contraseñas reales en este ejercicio.
