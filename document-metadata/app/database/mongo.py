from motor.motor_asyncio import AsyncIOMotorClient # realiza la importacion asincrona de mongoDB 
from app.core.config import settings # se llama la configuracion del objeto central

class MongoDB:
    client: AsyncIOMotorClient = None # defino una clase simple con el atributo y dejar guardada la conexion similar a redis y no cree una nueva instancia cada vez que se realice una solicitud

db = MongoDB() # conexion unica

async def connect_db():
    db.client = AsyncIOMotorClient(settings.MONGO_URL) # crea la conexion real al inicial fastAPI

async def close_db(): # se ejecuta al apagar la app
    db.client.close()

def get_collection(): # evito repetir codigo
    return db.client[settings.MONGO_DB].documents