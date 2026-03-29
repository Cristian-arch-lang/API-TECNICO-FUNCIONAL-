class Cita:
    def __init__(self, id, paciente, fecha, estado="pendiente"):
        self.id = id
        self.paciente = paciente
        self.fecha = fecha
        self.estado = estado
