from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
import models  # noqa: F401 - register User & Task tables before create_all
from routers.auth import router as auth_router
from routers.task import router as task_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Startup: create tables if they do not exist
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown: close DB connections cleanly
    engine.dispose()


app = FastAPI(
    title="Task Management API",
    description="Simple FastAPI learning project with SQLAlchemy ORM and JWT Auth.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(task_router)


@app.get("/", tags=["home"])
def home():
    return {"message": "FastAPI is running! Open /docs to test the API."}
