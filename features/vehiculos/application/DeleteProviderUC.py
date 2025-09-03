# Repository
from features.vehiculos.infrastructure.VehiculosRepository import VehiculosRepository


class DeleteProviderUC:
    def __init__(self, repository: VehiculosRepository):
        self.repository = repository

    async def execute_async(self, provider_id: int):
        return await self.repository.delete_provider(provider_id)
