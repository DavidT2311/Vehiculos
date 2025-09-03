# Providers repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository
# Providers DTO
from features.vehiculos.DTOs.SendVehiculosDTO import SendVehiculosDTO


class ModifyProviderUC:
    def __init__(self, repository: VehiculosRepository):
        self.repository = repository

    async def execute_async(self, placa: int, provider: SendVehiculosDTO):
        return await self.repository.modify_vehiculo(placa, provider)
