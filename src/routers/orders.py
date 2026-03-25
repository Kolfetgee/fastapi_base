from fastapi import APIRouter
from src.schemas import Order

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", response_model=Order)
def create_order(order: Order) -> Order:
    return order