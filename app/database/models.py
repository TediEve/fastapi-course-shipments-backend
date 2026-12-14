from datetime import datetime
from enum import Enum

from sqlmodel import Field, SQLModel


class ShipmentStatus(str, Enum):
    placed = 'placed'
    in_transit = 'in transit'
    delivered = 'delivered'
    shipped = 'out_for_delivery'


class Shipment(SQLModel, table=True):
    __tablename__ = 'Shipments'
    id: int = Field(primary_key=True)
    content: str
    weight: float = Field(le=25, ge=0.1)
    destination: int
    status: ShipmentStatus
    estimated_delivery: datetime