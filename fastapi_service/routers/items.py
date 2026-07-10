from fastapi import APIRouter, HTTPException, Request
from prometheus_client import Counter
from pydantic import BaseModel
from typing import List
from routers._instrumentation import request_log_context

router = APIRouter()

request_counter = Counter(
    "item_requests_total", "Total number of item requests", ["operation", "status"]
)


class Item(BaseModel):
    item_id: int
    name: str


@router.get("/", response_model=List[Item])
async def read_items(request: Request):
    """
    Retrieve a list of items.
    """
    with request_log_context():
        try:
            return [
                {"item_id": 1, "name": "Item One"},
                {"item_id": 2, "name": "Item Two"},
            ]
        except Exception:
            request_counter.labels(operation="read", status="error").inc()
            raise HTTPException(status_code=500, detail="Failed to retrieve items")


@router.post("/", response_model=Item)
async def create_item(request: Request, item: Item):
    """
    Create a new item.

    Args:
        item (Item): The item to create.

    Returns:
        Item: The created item.
    """
    with request_log_context():
        try:
            return {"item_id": 3, "name": item.name}
        except Exception:
            request_counter.labels(operation="create", status="error").inc()
            raise HTTPException(status_code=500, detail="Failed to create item")
