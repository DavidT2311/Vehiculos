# Pydantic
from pydantic import BaseModel
# Python
import decimal


class SendVehiculosDTO(BaseModel):
    placa: int
    modelo: str
    color: str
    precio: decimal.Decimal
