from pydantic import BaseModel, Field


class Item(BaseModel):
    name: str
    price: float | None = None
    is_offer: bool | None = None

class User(BaseModel):
    username: str
    email: str
    items: list[Item] = Field(default_factory=list)


class Order(BaseModel):
    user: User
    items: list[Item]
    total_price: float