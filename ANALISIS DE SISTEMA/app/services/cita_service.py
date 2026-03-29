from app.models.cita import Cita

citas_db = []
contador = 1

def crear_cita(data):
    global contador
    cita = Cita(contador, data.paciente, data.fecha)
    citas_db.append(cita)
    contador += 1
    return cita

def obtener_citas():
    return citas_db

def actualizar_estado(id, estado):
    for c in citas_db:
        if c.id == id:
            c.estado = estado
            return c
    return None
