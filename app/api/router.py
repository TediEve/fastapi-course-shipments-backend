
from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import ShipmentServiceDep
from app.api.schemas.shipments import ShipmentGet, ShipmentPost, ShipmentUpdate
from app.database.models import Shipment

router = APIRouter()

@router.get("/shipment", response_model=ShipmentGet)
async def get_shipment(id: int, service: ShipmentServiceDep) -> Shipment:
    shipment = await service.get(id)
    return shipment


@router.post("/shipment", response_model=None)
async def post_shipment(shipment: ShipmentPost, service: ShipmentServiceDep) -> Shipment:
    new_shipment = await service.create(shipment)
    assert new_shipment.id is not None
    return new_shipment



@router.patch("/shipment")
async def patch_shipment(id: int, shipment_update: ShipmentUpdate, service: ShipmentServiceDep) -> Shipment:
    update = shipment_update.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='No data provided for update'
        )

    return await service.update(id, update)


@router.delete("/shipment")
async def delete_shipment(id: int, service: ShipmentServiceDep) -> dict[str, str]:
    await service.delete(id)
    return {"detail": f"Shipment with id #{id} is deleted!"}

