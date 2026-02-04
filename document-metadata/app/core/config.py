# en este archivo declaro las variables de entorno creadas en el .env

import os # con este modulo de python lo importo para poder leer las variables de entorno
from dotenv import load_dotenv # llama la funcion que permite leer el archivo .env

load_dotenv() # abre y lee el archivo .env

class Settings: # creo la clase para centralizar la configuracion no crear valores quemados 
    MONGO_URL = os.getenv("MONGO_URL") # lee la variable de la url 
    MONGO_DB = os.getenv("MONGO_DB") # lee la variable 

settings = Settings() # crea el objeto global para user en el proyecto