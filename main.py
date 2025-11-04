from typing import List, Optional
from fastapi import Body, FastAPI, Path, Query
from pydantic import BaseModel, Field
from routers import items

app = FastAPI(
    title="FastAPI Demo App",
    description="A simple FastAPI learning project demonstrating routes, query params, path params, and request bodies.",
    version="1.0.0",
)
app.include_router(items.router)


# Basic route returning a welcome message
@app.get("/", summary="Root endpoint")
def root():
    return {"message": "Hello, World!"}


# Dynamic Route with a path parameter
@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}


# Route with query parameters
# @app.get("/items")
# def read_item(skip: int = 0, limit: int = 10):
#     """
#     Demonstrates query parameters.
#     Example: `/items?skip=5&limit=10`
#     """
#     return {"skip": skip, "limit": limit}


# Route that returns the square of a number
@app.get("/square/{number}")
def square(number: int = Path(..., description="Number to square")):
    # return the square of a number
    return {"number": number, "square": number**2}


# Route that accepts a JSON body using a Pydantic model
class Item(BaseModel):  # this is called a Pydantic model
    """Defines the structure and validation for an item."""

    name: str
    price: float
    tags: Optional[List[str]] = Field(
        default_factory=list, description="Optional list of tags"
    )


@app.post("/item/{item_id}", summary="Create an item")
def create_item(item_id: int, request: Item):
    """
    Accepts item data in the request body (JSON) and returns it back with the given item_id.
    
    Example `curl`:
    ```bash
    curl -X POST "http://127.0.0.1:8000/item/123" \
        -H "Content-Type: application/json" \
        -d '{"name": "Vansh", "price": 24, "tags": ["tech", "phone"]}'
    ```
    """
    return {"item_id": item_id, **request.model_dump()}


# Route with advanced query parameter validation
# Query from FastAPI is used for additional validation and metadata of query parameters
@app.get("/search")
def search_items(
    q: str = Query(
        default="default search",
        min_length=3,
        max_length=50,
        pattern="^[a-zA-Z0-9 ]*$",
        description="Search query string",
        example="iPhone",
    ),
    limit: int = Query(10, ge=1, le=100, description="Max number of results"),
):
    return {"query": q, "limit": limit}


# @app.put("/items/{item_id}")
# def update_item(
#     item_id: int = Path(..., ge=1, title="The ID of the item to update"),
#     category: str = Query("general", description="Item category"),
#     item: Item = Body(..., description="The item data to update"),
# ):
#     """
#     Updates an item with a given ID and category.
    
#     Example `curl`:
#     ```bash
#     curl -X PUT "http://127.0.0.1:8000/items/123?category=phones" \
#         -H "Content-Type: application/json" \
#         -d '{"name": "Redmi Note 9 Pro Max", "price": 18000}'
#     ```
#     """
#     return {"item_id": item_id, "category": category, **item.model_dump()}


# @app.delete("/items/{item_id}", summary="Delete an item")
# def delete_item(item_id: int = Path(..., ge=1, description="ID of item to delete")):
#     """Simulate deletion of an item."""
#     return {"message": f"Item {item_id} has been deleted successfully."}


@app.get("/discount", summary="Apply discount conditionally")
def apply_discount(price: float, discount: Optional[float] = None):
    """Applies discount only if provided."""
    final_price = price - discount if discount else price
    return {
        "original_price": price,
        "discount": discount or 0,
        "final_price": final_price,
    }
