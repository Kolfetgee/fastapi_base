from fastapi import APIRouter, HTTPException

from src.schemas import Item

router = APIRouter(prefix="/items", tags=["Items"])



items = {
    1: {"name": "phone", "price": 100},
    2: {"name": "laptop", "price": 500}
}


@router.get("/")
def read_items(skip: int = 0, limit: int = 10) -> dict[str, int]:
    return {"skip": skip, "limit": limit}


@router.post("/", response_model=Item)
def create_item(item: Item) -> Item:
    return item


@router.get("/{item_id}")
def check_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item is not found")
    return items[item_id]
