# Python
from typing import Optional
# Repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository


class GetAllProvidersUC:
    def __init__(self, repository: VehiculosRepository):
        self.repository = repository

    async def execute_async(self):
        return await self.repository.get_all_vehiculos()
