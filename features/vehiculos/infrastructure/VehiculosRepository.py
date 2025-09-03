# Python
from typing import Optional
# SQLAlchemy
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select, desc, asc, or_, String, func
# Context
from contexto.Context import Vehiculos
# DTOs
from features.vehiculos.DTOs.SendVehiculosDTO import SendVehiculosDTO


class VehiculosRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # Metodo para obtener todos los registros
    async def get_all_vehiculos(self) -> list[SendVehiculosDTO]:
        list_vehiculos = await self.db.execute((select(Vehiculos)))

        return [SendVehiculosDTO.model_validate({
            'placa': vehiculo.placa,
            'modelo': vehiculo.modelo,
            'color': vehiculo.color,
            'precio': vehiculo.precio
        }) for vehiculo in list_vehiculos.scalars().all()]

    # Metodo para obtener por su ID
    async def get_vehiculo_by_id(self, placa: int) -> SendVehiculosDTO:
        vehiculo = await self.__get_vehiculo_by_id(placa)
        return vehiculo

    # Metodo para agregar
    async def add_vehiculo(self, vehiculo: SendVehiculosDTO) -> SendVehiculosDTO:
        new_vehiculo = Vehiculos(**vehiculo.dict())
        self.db.add(new_vehiculo)

        await self.__save_data(vehiculo=new_vehiculo)
        return new_vehiculo

    # Metodo para modificar
    async def modify_vehiculo(self, placa: int, vehiculo: SendVehiculosDTO) -> SendVehiculosDTO:
        actual_vehiculo = await self.__get_vehiculo_by_id(placa)

        for key, value in vehiculo.dict(exclude_unset=True).items():
            setattr(actual_vehiculo, key, value)

        await self.__save_data(vehiculo=actual_vehiculo)
        return "Modificado"

    # Metodo para eliminar
    async def delete_provider(self, placa: int) -> SendVehiculosDTO:
        vehiculo = await self.__get_vehiculo_by_id(placa)

        await self.db.delete(vehiculo)
        await self.db.commit()
        return "Eliminado"

    # Metodo para obtener por el ID (Sin validar)
    async def __get_vehiculo_by_id(self, placa: int):
        vehiculo = await self.db.execute(select(Vehiculos).where(Vehiculos.placa == placa))
        vehiculo = vehiculo.scalars().first()
        return vehiculo

    # Metodo para guardar los datos en la base de datos
    async def __save_data(self, vehiculo):
        await self.db.commit()
        await self.db.refresh(vehiculo)
