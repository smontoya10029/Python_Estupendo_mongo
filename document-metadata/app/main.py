from fastapi import FastAPI # se realiza la importacion de la clase del framework de FastAPI
from app.database.mongo import connect_db, close_db # realizo el llamado de las funciones asyncronas creadas 
from app.routers import documents # realizo la importacion donde se encuentran las pis creadas

app = FastAPI(title="Metadata API") # se crea la aplicacion para el fastAPI, tambien realizo la configuracion del Swagger y obtener los protocolos http para los verbos

app.include_router(documents.router) # realizo el caergue de los endpoint creados en documents.py

@app.on_event("startup")
async def startup():
    await connect_db() # realizo la conexion una vez se ejecute el app y abro la conexion async a mongo con el motor

@app.on_event("shutdown")
async def shutdown():
    await close_db() # cuando se realiza la detencion del app cierra la conexiones existentes