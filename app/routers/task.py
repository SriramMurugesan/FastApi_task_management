from fastapi import APIRouter,Depends,HTTPException,Response,status,Query
from app.schemas.task import TaskCreate,TaskUpdate,TaskResponse
from app.models.task import Task
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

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
    try:
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
    except SQLAlchemyError:
        db.rollback()
         
    return new_task

@router.get("/",
            response_model=list[TaskResponse]
            )
def get_tasks(db:Session=Depends(get_db)): # select * from table
    tasks = db.query(Task).all()
    return tasks # with user_id

@router.get("/{task_id}",
            response_model=TaskResponse)
def get_task_by_id(task_id:int,db:Session=Depends(get_db)):
    task = db.query(Task).filter(Task.id==task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task Not Found"
        )
    return task

@router.put("/{task_id}",response_model=TaskResponse) #path parameter 
def update_tasks(task_id:int,
                 taskdata:TaskUpdate,
                 db:Session=Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first() # title:javascript,descript,priortity,compl
    if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task Not Found"
            )
    update_task = taskdata.model_dump(exclude_unset=True)
    for field,value in update_task.items():
        if field in {"title", "priority", "completed"} and value is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null"
            )
        setattr(task, field, value)
        try:
            db.commit()
            db.refresh(task)
        except SQLAlchemyError:
             db.rollback()
    return task

@router.delete("/{task_id}",
               status_code=status.HTTP_204_NO_CONTENT
               )
def delete_tasks(task_id:int,db:Session=Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task Not Found"
            )
    try:
        db.delete(task)
        db.commit()
        db.refresh(task)
    except SQLAlchemyError:
        db.rollback()

    return {
        "message":"task deleted"
            }