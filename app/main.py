from typing import Any

from fastapi import FastAPI, HTTPException, status
from scalar_fastapi import get_scalar_api_reference

from app.database import save, shipments
from app.schemas import ShipmentGet, ShipmentPost, ShipmentUpdate

app = FastAPI()

# @app.get("/shipment/latest")
# def get_latest_shipment():
#     latest_id = max(shipments)
#     return {"id": latest_id, **shipments[latest_id]}


@app.get("/shipment", response_model=ShipmentGet)
def get_shipment(id: int | None = None):
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found"
        )
    shipment = shipments[id]
    # return Shipment(content=shipment['content'], weight=shipment['weight'])
    return shipment

@app.post("/shipment")
def post_shipment(shipment: ShipmentPost) -> dict[str, int]:
    new_id = max(shipments) + 1
    shipments[new_id] = {
        **shipment.model_dump(exclude_unset=True),
        "id": new_id,
        "weight": shipment.weight,
        "status": "placed",
    }
    save()
    return {"id": new_id}


@app.put("/shipment")
def update_shipment(
    id: int, body: ShipmentGet
) -> dict[str, Any]:
    shipments[id].update(body.model_dump(exclude_unset=True))
    save()
    return shipments[id]


@app.patch("/shipment", response_model=ShipmentGet)
def patch_shipment(id: int, body: ShipmentUpdate):
    shipments[id].update(body.model_dump(exclude_unset=True))
    save()
    return shipments[id]


@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found",
        )
    shipments.pop(id)
    return {"detail": f"Shipment with id {id} is deleted!"}


# @app.get('/shipment/{field}')
# def get_shipment_field(field: str, id: int) -> dict[str, Any]:
#     return {
#         field: shipments[id][field]
#     }


@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(openapi_url=app.openapi_url, title="Scalar API")
