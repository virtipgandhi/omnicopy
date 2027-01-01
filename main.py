from random import randint

from fastapi import FastAPI, HTTPException
from typing import Any
from datetime import datetime


app = FastAPI(root_path = "/api/v1")

@app.get("/")
async def root():
    return{"message": "Heyy dear!!"}

# Basic data structure

# Campaigns:
# - campaign_id
# - name
# - due_date
# - created_at

# Pieces:
# - piece_id
# - campaign_id
# - name
# - content
# - content_type
# - created_at


data : Any = [
    {
        "campaign_id": 1,
        "name" : "Summer post",
        "due_date" : datetime.now(),
        "created_at" : datetime.now()
    },
    {
        "campaign_id": 2,
        "name" : "Winter post",
        "due_date" : datetime.now(),
        "created_at" : datetime.now()

    }
]

@app.get("/campaigns")
async def read_campaigns():
    return {"campaigns": data}


@app.get("/campaigns/{id}")
async def read_campaign(id: int):
    for campaign in data:
        if campaign.get("campaign_id") == id:
            return {"campaign": campaign}
    
    raise HTTPException(status_code= 404)

@app.post("/campaigns")
async def create_campaign(body: dict[str, Any]):

    new : Any = {
        "campaign_id": randint(100,1000),
        "name" : body.get("name"),
        "due_date" : body.get("due_date"),
        "created_at" : datetime.now()
    }
    data.append(new)
    return{"campaign": new}
