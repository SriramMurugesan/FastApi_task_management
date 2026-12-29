from fastapi import FastAPI
from typing import Optional
from app.database import Base,engine
from app.models import task
from app.routers import task
from app.routers import auth
Base.metadata.create_all(bind=engine)

app = FastAPI( title = "Task Management API",
              description="Understanding backend fastapi endpoints")

app.include_router(task.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return { 
        "message":"fastapi running successfully"
    }
