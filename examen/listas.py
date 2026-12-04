# SIMULACRO — Datos iniciales entregados por el profesor ficticio.
# No modificar estos datos directamente en el código para superar pruebas.
# Cada incidencia es un diccionario dentro de una lista.
# El técnico asignado está representado por otro diccionario.
INCIDENCIAS = [
    {"id": 101, "equipo": "SRV01", "tipo": "red", "prioridad": 3,
     "estado": "abierta", "minutos": 30, "tecnico": {"nombre": "Ana", "turno": "mañana"}},
    {"id": 102, "equipo": "PC02", "tipo": "hardware", "prioridad": 2,
     "estado": "cerrada", "minutos": 45, "tecnico": {"nombre": "Luis", "turno": "tarde"}},
    {"id": 103, "equipo": "FW01", "tipo": "red", "prioridad": 3,
     "estado": "abierta", "minutos": 60, "tecnico": {"nombre": "Ana", "turno": "mañana"}},
    {"id": 104, "equipo": "PC04", "tipo": "software", "prioridad": 1,
     "estado": "cerrada", "minutos": 15, "tecnico": {"nombre": "Marta", "turno": "tarde"}},
    {"id": 105, "equipo": "SRV02", "tipo": "software", "prioridad": 2,
     "estado": "abierta", "minutos": 25, "tecnico": {"nombre": "Luis", "turno": "tarde"}},
    {"id": 106, "equipo": "PC06", "tipo": "hardware", "prioridad": 1,
     "estado": "abierta", "minutos": 5, "tecnico": {"nombre": "Marta", "turno": "tarde"}},
]

# Constantes para validar datos.
ESTADOS = ["abierta", "cerrada"]
TIPOS = ["red", "hardware", "software"]
PRIORIDADES = [1, 2, 3]
