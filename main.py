from fastapi import FastAPI
from typing import Optional

from routers.task import router as task_router

app = FastAPI()

app.include_router(task_router)

@app.get("/")
def home():

    return { 
        "message":"fastapi running successfully"
    }
