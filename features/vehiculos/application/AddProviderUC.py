# Repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository
# DTOs
from features.vehiculos.DTOs.SendVehiculosDTO import SendVehiculosDTO


class AddProviderUC:
    def __init__(self, repository: VehiculosRepository):
        self.repository = repository

    async def execute_async(self, provider: SendVehiculosDTO):
        return await self.repository.add_vehiculo(provider)
