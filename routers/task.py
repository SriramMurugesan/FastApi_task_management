from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from auth import get_current_user
from database import get_db
from models import Task, User
from schemas.task import TaskCreate, TaskResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_user_task_or_error(task_id: int, db: Session, current_user: User) -> Task:
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    if task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to access another user's task",
        )
    return task


# CREATE
@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_task = Task(**task_data.model_dump(), owner_id=current_user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


# READ ALL (with filtering, search, and pagination)
@router.get("/", response_model=list[TaskResponse])
def get_tasks(
    completed: bool | None = Query(default=None),
    priority: int | None = Query(default=None, ge=1, le=5),
    search: str | None = Query(default=None),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    stmt = select(Task).where(Task.owner_id == current_user.id)

    if completed is not None:
        stmt = stmt.where(Task.completed == completed)
    if priority is not None:
        stmt = stmt.where(Task.priority == priority)
    if search:
        stmt = stmt.where(Task.title.ilike(f"%{search}%"))

    stmt = stmt.order_by(Task.id.desc()).offset(skip).limit(limit)
    return db.execute(stmt).scalars().all()


# READ ONE
@router.get("/{task_id}", response_model=TaskResponse)
def get_task_by_id(
    task_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_user_task_or_error(task_id, db, current_user)


# UPDATE (PUT)
@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_data: TaskCreate,
    task_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = get_user_task_or_error(task_id, db, current_user)
    for field, value in task_data.model_dump().items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


# DELETE
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = get_user_task_or_error(task_id, db, current_user)
    db.delete(task)
    db.commit()
