from fastapi import FastAPI, Query, Path, Body, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
import requests

# cd C:\Users\belki\source\repos\fastAPI
# in Unicorn (Powershell) run a server: python -m uvicorn main:app --reload
# http://127.0.0.1:8000/ - the server in browsers


app = FastAPI()  

# basic download
@app.get("/")  
def root():
    return {"message": "Hello World"}  

# 127.0.0.1:8000/items/3
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

# 127.0.0.1:8000/search/?q=python&limit=5
@app.get("/search/")
def search(q: Optional[str] = None, limit: int = 10):
    return {"query": q, "limit": limit}

# 127.0.0.1:8000/users/5
@app.get("/users/{user_id}")
def get_user(user_id: int = Path(..., gt=0), active: bool = True):
    return {"user_id": user_id, "active": active}

# JSON command
"""
$url = "http://127.0.0.1:8000/items/"

$body = @{
    name = "Laptop"
    price = 999.99
    is_offer = $true
} | ConvertTo-Json

Invoke-RestMethod -Uri $url -Method Post -Body $body -ContentType "application/json"
"""
# defines Item object
class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None
# creates JSON Items via command
@app.post("/items/")
def create_item(item: Item):
    print(item, item.name, item.price, item.is_offer)
    return item

"""
$uri = "http://127.0.0.1:8000/items/1"

$body = @{
    name  = "Laptop"
    price = 999.99
} | ConvertTo-Json

Invoke-RestMethod -Uri $uri -Method Put -Body $body -ContentType "application/json"
"""
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    print("app.put: " + str(item_id), "item: " + str(item))
    return {"item_id": item_id, "item": item}
base_url = "http://127.0.0.1:8000/items/1"
# requests.put(base_url, json={"name": "Item A", "price": 100})

"""
$body = @{
    price = 120
} | ConvertTo-Json

Invoke-RestMethod -Uri $uri -Method Patch -Body $body -ContentType "application/json"
"""
@app.patch("/items/{item_id}")
def patch_item(item_id: int, item: dict):
    print("app.patch: " + str(item_id), "item: " + str(item))
    return {"item_id": item_id, "updated_fields": item}

"""
Invoke-RestMethod -Uri $uri -Method Delete
"""
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    print("app.delete: " + str(item_id))
    return {"deleted": item_id}

"""
$uri = "http://localhost:8000/create/"

Invoke-RestMethod -Uri $uri -Method Post
"""
@app.post("/create/", status_code=status.HTTP_201_CREATED)
def create():
    print("app.post: " + str(status.HTTP_201_CREATED))
    return {"status": "created"}


"""
try {
    Invoke-RestMethod -Uri $uri -Method Get
} catch {
    Write-Host $_.Exception.Response.StatusCode.value__
}
"""
@app.get("/error/")
def raise_error():
    print("app.get: Item not found")
    raise HTTPException(status_code=404, detail="Item not found")

"""
$uri = "http://localhost:8000/filter/?price=120"

Invoke-RestMethod -Uri $uri -Method Get
"""
@app.get("/filter/")
def filter_items(price: float = Query(..., gt=0, lt=1000)):
    print("app.get: " + str(price))
    return {"price": price}

"""
$uri = "http://localhost:8000/combine/"

$body = @{
    user = @{
        username = "john"
    }
    item = @{
        name = "Book"
        price = 10.5
    }
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri $uri -Method Post -Body $body -ContentType "application/json"
"""
class User(BaseModel):
    username: str

@app.post("/combine/")
def combine(user: User, item: Item):
    print("app.post: " + str(user) + "app.post: " + str(item))
    return {"user": user, "item": item}

"""
$uri = "http://localhost:8000/list/"

$body = @(1, 2, 3, 4) | ConvertTo-Json

Invoke-RestMethod -Uri $uri -Method Post -Body $body -ContentType "application/json"
"""
@app.post("/list/")
def list_items(items: List[int]):
    print("app.delete: " + str(items))
    return {"items": items}

"""
$uri = "http://localhost:8000/response/"

Invoke-RestMethod -Uri $uri -Method Get
"""
@app.get("/response/", response_model=Item)
def response_example():
    print("app.get: responsed")
    return {"name": "Book", "price": 10.5}

"""
$base = "http://localhost:8000/dep/"
$params = "?q=hello"

Invoke-RestMethod -Uri ($base + $params) -Method Get
"""
def common_params(q: Optional[str] = None):
    return {"q": q}

@app.get("/dep/")
def dependency(params: dict = common_params()):
    return params