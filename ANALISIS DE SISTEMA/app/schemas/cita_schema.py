from pydantic import BaseModel

class CitaCreate(BaseModel):
    paciente: str
    fecha: str

class CitaResponse(BaseModel):
    id: int
    paciente: str
    fecha: str
    estado: str
