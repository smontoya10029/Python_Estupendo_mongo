from fastapi import APIRouter, HTTPException # aqui realizo el llamado de las apis para las creaciones independientes, y manejo de peticiones http con sus respectivos verbos
from app.schemas.document import DocumentCreate # realizo el llamado del esquema para validar los objetos que se utilizan y sus respectivas validaciones
from app.services import document_service # realizo la importacion del negocio para recepcionar las peticiones y la delegacion de los servicios 

router = APIRouter(prefix="/v1/documents", tags=["documents"]) # declaro el inicio de cada endpoint

@router.post("/") # defino el verbo para el endpoint
async def create(doc: DocumentCreate): # obtengo el json y realizo las validaciones con pydantic tambien defino que la funcion es asincrona 
    try:
        id = await document_service.create_document(doc.dict()) # realizo el llamado del servicio y espero el resultado asincrono 
        return {"id": id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) # capturo la exp si se encuentra el error 

@router.get("/") # defino el verbo para el endpoint
async def list_all():
    return await document_service.get_documents()