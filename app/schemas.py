from datetime import datetime

from pydantic import BaseModel, Field

from app.database.models import ShipmentStatus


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
    estimated_delivery: datetime

class ShipmentPost(ShipmentBase):
    pass

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus | None = Field(default=None, description='An enum value for the shipment status.')
    estimated_delivery: datetime | None = Field(default=None)