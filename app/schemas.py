from enum import Enum

from pydantic import BaseModel, Field


class ShipmentStatus(str, Enum):
    placed = 'placed'
    in_transit = 'in transit'
    delivered = 'delivered'
    shipped = 'shipped'

class ShipmentBase(BaseModel):
    content: str = Field(
        description="Type of item shipped", max_length=100
    )
    weight: float = Field(
        description="Weight of item in kg", le=25, ge=0.1
    )
    destination: int | None = Field(
        description="Destination zip code", default=None
    )

class ShipmentGet(ShipmentBase):    
    status: ShipmentStatus = Field(description='An enum value for the shipment status.')


class ShipmentPost(ShipmentBase):
    pass

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus = Field(description='An enum value for the shipment status.')
