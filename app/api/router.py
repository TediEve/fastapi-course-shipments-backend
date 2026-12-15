from datetime import datetime, timedelta, timezone

from fastapi import status, APIRouter, HTTPException

from app.api.schemas.shipments import ShipmentGet, ShipmentPost, ShipmentUpdate
from app.database.models import Shipment, ShipmentStatus
from app.database.session import SessionDep

router = APIRouter()

@router.get("/shipment", response_model=Shipment)
async def get_shipment(id: int, session: SessionDep):
    shipment = await session.get(Shipment, id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found"
        )
    return shipment


@router.post("/shipment", response_model=None)
async def post_shipment(shipment: ShipmentPost, session: SessionDep) -> dict[str, int]:
    new_shipment = Shipment(
        **shipment.model_dump(),
        status=ShipmentStatus.placed,
        estimated_delivery=datetime.now(timezone.utc) + timedelta(days=3),
    )
    session.add(new_shipment)
    await session.commit()
    await session.refresh(new_shipment)
    assert new_shipment.id is not None
    return {"id": new_shipment.id}



@router.patch("/shipment", response_model=Shipment)
async def patch_shipment(id: int, shipment_update: ShipmentUpdate, session: SessionDep):
    update = shipment_update.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='No data provided for update'
        )
    shipment = await session.get(Shipment, id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shipment with id {id} not found",
        )
    shipment.sqlmodel_update(
        update
    )
    session.add(shipment)
    await session.commit()
    session.refresh(shipment)
    return shipment


@router.delete("/shipment")
async def delete_shipment(id: int, session: SessionDep) -> dict[str, str]:
    shipment = session.get(Shipment, id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shipment with id {id} not found",
        )
    await session.delete(await session.get(Shipment, id))
    await session.commit()
    return {"detail": f"Shipment with id #{id} is deleted!"}

