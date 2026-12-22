from fastapi import APIRouter

from schemas.task import Task,TaskResponse

router = APIRouter(prefix="/tasks",tags=["tasks"])


@router.post("/",response_model=TaskResponse,status_code=201)
def create_tasks(task:Task):
    return {"id":1,
            "title":task.title,
            "description":task.description,
            "priority":task.priority,
            "completed":task.completed
            }

@router.get("/")
def get_tasks(skip:int =0,limit:int = 10 ):
    return {"skip":skip,
            "limit":limit}

@router.get("/{task_id}")
def get_task_by_id(task_id:int):
    return {"message":task_id}

@router.put("/")
def update_tasks():
    return {"message":"task updated"}

@router.delete("/")
def delete_tasks():
    return {"message":"task deleted"}