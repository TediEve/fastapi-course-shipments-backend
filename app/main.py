from typing import Any

from fastapi import FastAPI, HTTPException, status
from scalar_fastapi import get_scalar_api_reference

from app.database import ShipmentsDB
from app.schemas import ShipmentGet, ShipmentPost, ShipmentUpdate

db = ShipmentsDB()

app = FastAPI()

@app.get("/shipment", response_model=ShipmentGet)
def get_shipment(id: int | None = None):
    shipment = db.get(id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found"
        )
    return shipment

@app.post("/shipment")
def post_shipment(shipment: ShipmentPost) -> dict[str, int]:
    new_id = db.create(shipment)
    return {"id": new_id}


@app.patch("/shipment", response_model=ShipmentGet)
def patch_shipment(id: int, shipment: ShipmentUpdate):
    shipment = db.update(id, shipment)
    return shipment


@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    db.delete(id)


@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(openapi_url=app.openapi_url, title="Scalar API")
