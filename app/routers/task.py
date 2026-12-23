from fastapi import APIRouter,Depends,HTTPException,Response,status

from app.schemas.task import TaskCreate,TaskUpdate,TaskResponse
from app.models.task import Task
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/tasks",tags=["tasks"])



@router.post("/",
             response_model=TaskResponse,
             status_code=status.HTTP_201_CREATED
             )
def create_tasks(task:TaskCreate,db:Session=Depends(get_db)): # dependency injection
    new_task = Task(
        title = task.title,
        description = task.description,
        priority = task.priority,
        completed = task.completed
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get("/",
            response_model=list[TaskResponse]
            )
def get_tasks(db:Session=Depends(get_db)): # select * from table
    tasks = db.query(Task).all()
    return tasks 

@router.get("/{task_id}")
def get_task_by_id(task_id:int):
    return {"message":task_id}

@router.put("/")
def update_tasks():
    return {"message":"task updated"}

@router.delete("/")
def delete_tasks():
    return {"message":"task deleted"}