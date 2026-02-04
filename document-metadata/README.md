# inicio de proyecto

python -m venv venv crear el entorno virtual de python
py -m pip install -r requirements.txt para realizar la instalaccion de los requerimientos ah utilizar en el proceso

# Metadata Documents API

API desarrollada con FastAPI y MongoDB (Motor Async).

## Arquitectura

- routers: Endpoints
- schemas: Validaciones con Pydantic
- services: Lógica de negocio
- database: Conexión Mongo async
- core: Configuración

## Asincronía

- Uso de Motor (driver async oficial)
- Endpoints 100% async/await
- asyncio.sleep para simular latencia real
- Cursores asíncronos de Mongo

## Seguridad

- Credenciales mediante .env
- Manejo de excepciones controlado
- Tipado con Pydantic

## Ejecutar

docker compose up --build

## Endpoints

POST /documents  
GET  /documents

## validacion y pruebas de Swagger

http://localhost:8000/docs