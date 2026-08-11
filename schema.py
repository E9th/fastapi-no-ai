from pydantic import BaseModel

# base class
class ItemModel(BaseModel):
    title: str
    description: str
    price: float

# request
class ItemCreate(ItemModel):
    pass

# respond
class ItemRespond(ItemModel):
    id: int
    class Config:
        from_attributes = True