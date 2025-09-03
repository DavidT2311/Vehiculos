# SQLAlchemy
from sqlalchemy import BigInteger, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column
# Python
import decimal
# Core
from core.database import Base


class Vehiculos(Base):
    __tablename__ = 'vehiculos'

    placa: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )
    modelo: Mapped[str] = mapped_column(String(40), nullable=False)
    color: Mapped[str] = mapped_column(String(40), nullable=False)
    precio: Mapped[decimal.Decimal] = mapped_column(Numeric(10, 2), nullable=False)
