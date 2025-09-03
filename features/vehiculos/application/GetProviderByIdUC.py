# Repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository


class GetProviderByIdUC:
    def __init__(self, repository: VehiculosRepository):
        self.repository = repository

    async def execute_async(self, provider_id: int):
        return await self.repository.get_vehiculo_by_id(provider_id)
