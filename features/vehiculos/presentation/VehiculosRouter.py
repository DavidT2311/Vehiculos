# Python
from typing import Optional
# FastAPI
from fastapi import APIRouter, Depends, Body
# SQLAlchemy
from sqlalchemy.ext.asyncio import AsyncSession
# Database
from core.database import get_db
# Repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository
# Application
from features.vehiculos.application.GetAllProvidersUC import GetAllProvidersUC
from features.vehiculos.application.GetProviderByIdUC import GetProviderByIdUC
from features.vehiculos.application.AddProviderUC import AddProviderUC
from features.vehiculos.application.ModifyProviderUC import ModifyProviderUC
from features.vehiculos.application.DeleteProviderUC import DeleteProviderUC
# DTO
from features.vehiculos.DTOs.SendVehiculosDTO import SendVehiculosDTO

router = APIRouter()


def get_repository(db: AsyncSession = Depends(get_db)) -> VehiculosRepository:
    return VehiculosRepository(db)


@router.get("/GetAllVehiculos")
async def get_all_providers(repository: VehiculosRepository = Depends(get_repository)):
    use_case = GetAllProvidersUC(repository)
    return await use_case.execute_async()


@router.get("/GetVehiculoById/{placa}")
async def get_provider_by_id(provider_id: int, repository: VehiculosRepository = Depends(get_repository)):
    use_case = GetProviderByIdUC(repository)
    return await use_case.execute_async(provider_id)


@router.post("/AddVehiculo")
async def add_provider(provider: SendVehiculosDTO, repository: VehiculosRepository = Depends(get_repository)):
    use_case = AddProviderUC(repository)
    return await use_case.execute_async(provider)


@router.put("/ModifyVehiculo/{placa}")
async def modify_provider(
        placa: int,
        provider: SendVehiculosDTO,
        repository: VehiculosRepository = Depends(get_repository)
):
    use_case = ModifyProviderUC(repository)
    return await use_case.execute_async(placa, provider)


@router.delete("/DeleteVehiculo/{placa}")
async def delete_provider(placa: int, repository: VehiculosRepository = Depends(get_repository)):
    use_case = DeleteProviderUC(repository)
    return await use_case.execute_async(placa)
