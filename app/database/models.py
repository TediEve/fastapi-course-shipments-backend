from datetime import datetime
from enum import Enum

from sqlmodel import Column, DateTime, Field, SQLModel


class ShipmentStatus(str, Enum):
    placed = 'placed'
    in_transit = 'in transit'
    delivered = 'delivered'
    out_for_delivery = 'out_for_delivery'


class Shipment(SQLModel, table=True):
    __tablename__ = 'Shipments'
    id: int | None = Field(default=None, primary_key=True)
    content: str
    weight: float = Field(le=25, ge=0.1)
    destination: int | None = Field(default=None)
    status: ShipmentStatus
    estimated_delivery: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )