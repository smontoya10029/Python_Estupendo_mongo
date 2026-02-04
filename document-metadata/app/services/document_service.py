import asyncio # importa la libreria nativa para la programacion asincrona
from bson import ObjectId # realizo las busquedas por ID en este momento aqui aun no la utilizo pero se deja para futuras busquedas
from app.database.mongo import get_collection # aqui llamo la funcion que me devuelve la coleccion documents

async def simulate_latency():
    await asyncio.sleep(0.3) # aqui realzio las simulaciones de latencia para simular las llamadas reales a servicios tiempos de red y la carga de la bd 

async def create_document(data: dict): # se realiza la validacion asincrona del negocio 
    await simulate_latency() # simula el tiempo de procesamiento

    collection = get_collection() # aqui obtengo la bd y la collection 
    result = await collection.insert_one(data) # aqui realiza el guardado y retonar el resultado

    return str(result.inserted_id) # devolucion del id de mongo

async def get_documents(): # ejecuto el verbo get
    await simulate_latency() # simula el tiempo de procesamiento

    collection = get_collection() # aqui obtengo la bd y la collection 
    docs = [] # se prepara la lista de la salida 

    async for doc in collection.find(): # aqui es el motor asincrono itera sin bloqueos lectura eficiente
        doc["id"] = str(doc["_id"]) # aqui realizo la transformacion de los datos ya que mongo utiliza _id y api devuelve id 
        del doc["_id"] #
        docs.append(doc) # aqui preparo la respuesta 

    return docs # y retono el objeto del get solicitante 