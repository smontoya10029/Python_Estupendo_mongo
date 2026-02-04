from pydantic import BaseModel, Field # realizo la importacion para crear esquemas de validacion, y confiiguracion de capos de valores por defecto
from typing import Optional # permite declarar campos opcionales como strin o none etc 
from datetime import datetime # para obtener las fechas reales del sistema 

class DocumentCreate(BaseModel): # creacion del modelo o objeto para la creacion del documento 
    name: str # campo obligatorio tipo texto si se envia un valor diferente lo rechaza por pydantic
    type: str # validacion del tipo del documento con string 
    size: int # tamaño este debe ser de tipo int 

class Document(DocumentCreate): # aqui agrego y heredo el objeto 
    id: Optional[str] # realizo la representacion del mongo el id cifrado mongo lo genera 
    created_at: datetime = Field(default_factory=datetime.utcnow) # aqui tomo la fecha automatica