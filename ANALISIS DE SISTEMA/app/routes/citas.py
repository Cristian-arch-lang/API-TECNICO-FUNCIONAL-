from fastapi import APIRouter, HTTPException
from app.schemas.cita_schema import CitaCreate
from app.services import cita_service

router = APIRouter(prefix="/citas", tags=["Citas"])

@router.post("/")
def crear(data: CitaCreate):
    return cita_service.crear_cita(data)

@router.get("/")
def listar():
    return cita_service.obtener_citas()

@router.put("/{id}")
def actualizar(id: int, estado: str):
    cita = cita_service.actualizar_estado(id, estado)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return cita
