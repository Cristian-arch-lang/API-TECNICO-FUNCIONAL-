# API de Citas Médicas (MVP)

## Descripción
Sistema básico para gestión de citas médicas.

## Tecnologías
- Python
- FastAPI

## Funcionalidades
- Crear citas
- Listar citas
- Actualizar estado

## Endpoints

POST /citas  
GET /citas  
PUT /citas/{id}

## Ejecución

pip install fastapi uvicorn
python -m uvicorn app.main:app --reload
