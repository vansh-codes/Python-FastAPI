from fastapi import APIRouter, HTTPException, status, Query, Path
from typing import List
from pydantic import BaseModel

router = APIRouter(
    prefix="/items",  # all routes here start with /items
    tags=["Items"],  # groups endpoints in OpenAPI docs
)


class Item(BaseModel):
    id: int
    name: str
    price: float


# In-memory "db" for demo
DB = {}


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=Item, summary="Create item"
)
def create_item(item: Item):
    print(item)
    if item.id in DB:
        raise HTTPException(status_code=400, detail="Item already exists")
    DB[item.id] = item
    return item


@router.get("/", response_model=List[Item], summary="List items")
def list_items(skip: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=100)):
    items = list(DB.values())[skip : skip + limit]
    return items


@router.get("/{item_id}", response_model=Item, summary="Get item by ID")
def get_item(item_id: int = Path(..., ge=1)):
    item = DB.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
