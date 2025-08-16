from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

class Item(BaseModel):
    item_name: str
    status: str
    contact: str
    description: str | None = None

app = FastAPI(
    title="Lost & Found API",
    description="A simple API to post and view lost or found items.",
    version="1.0.0",
)

lost_and_found_db: List[Item] = [
    Item(item_name="Red Scarf", status="lost", contact="user1@example.com", description="Found near the library."),
    Item(item_name="Laptop Charger", status="found", contact="user2@example.com", description="Dell brand charger."),
]

@app.get("/")
async def root():
    return {"message": "Welcome to the Lost & Found API! Go to /docs to see the endpoints."}

@app.get("/items", response_model=List[Item])
async def get_all_items():
    return lost_and_found_db

@app.post("/items", response_model=Item, status_code=201)
async def create_item(item: Item):
    lost_and_found_db.append(item)
    return item