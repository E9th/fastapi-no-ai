from fastapi import FastAPI, Depends, HTTPException

from typing import List

from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schema import ItemCreate, ItemRespond
from models import ItemBase


# sync schema
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/items", response_model=ItemRespond)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = ItemBase(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/{item_id}", response_model=ItemRespond)
def read_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(ItemBase).filter(ItemBase.id == item_id).first()
    return db_item

@app.get("/items", response_model=List[ItemRespond])
def read_all_item(db: Session = Depends(get_db)):
    db_item = db.query(ItemBase).all()
    return db_item

@app.put("/items/{item_id}", response_model=ItemRespond)
def edit_item(item_id: int, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(ItemBase).filter(ItemBase.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    for key, value in item.model_dump().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/items/{item_id}", response_model=ItemRespond)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(ItemBase).filter(ItemBase.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {"message":"Item deleted"}

@app.get("/")
def hello_world():
    return {"message":"hello world"}


#################################################################################################
# ตัวอย่างกรณีไม่ใช้ double asterisk
# db_item = ItemBase(
#     title = item.title,               # ดึงชื่อมาใส่
#     description = item.description,   # ดึงรายละเอียดมาใส่
#     price = item.price                # ดึงราคามาใส่
# )

# @app.delete("/item/{item_id}")
# def delete_item(item_id: int, item: ItemModel):
#     return {"message": f"Item {item_id} deleted"}

# @app.put("/items/{item_id}")
# def edit_item(item_id: int, item: ItemModel):
#     return {"id": item_id, "request_body": item}

# @app.get("/items/{item_id}")
# def read_item(item_id: int, 
#               search: Union[str, None] = None, 
#               brands: Union[str, None] = None):
#     return {"item_id":item_id, "search":search, "brands":brands}

# @app.post("/items")
# async def create_item(request: Request):
#     body = await request.json()
#     return {"request body": body }

# @app.post("/items")
# def create_item(item: Item_model):
#     return {"request body": item }

# @app.put("/items/{item_id}")
# def edit_item(item_id: int, item: Item_model):
#     return {"id": item_id, "request_body": item}

# @app.delete("/item/{item_id}")
# def delete_item(item_id: int, item: Item_model):
#     return {"message": f"Item {item_id} deleted"}
