# Uvicorn
import uvicorn
# FastAPI
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
# Settings
from core.settings import settings
from features.vehiculos.presentation import VehiculosRouter


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Rutas de proveedores
app.include_router(VehiculosRouter.router, prefix="/api/v1/vehiculos", tags=["Vehiculos"])

if __name__ == "__main__":
    uvicorn.run("main:app", port=5000, reload=True)
