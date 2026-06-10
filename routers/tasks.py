from fastapi import APIRouter

from repositories.task_repo import TaskRepository
from db.db import db
from schemas.tasks import Task
from services.task_services import create_task, delete_task, get_task, get_tasks, update_task


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
)

repo = TaskRepository(db=db)

@router.post("/")
def create(task: Task):
    task = create_task(task_repo=repo, task=task)
    return task

@router.get("/")
def get_all_tasks() -> dict[str, Task] | None:
    return get_tasks(task_repo=repo)

@router.get("/{id}") 
def get_task_by_id(id: str) -> dict[str, Task]:
    task = get_task(task_repo=repo, task_id=id)
    return {id: task}

@router.delete("/{id}")
def delete(id: str) -> bool:
    result = delete_task(task_repo=repo, task_id=id)
    return result

@router.put("/{id}")
def update(id: str, new_task: Task) -> Task:
    result = update_task(task_repo=repo, task_id=id, updated_task=new_task)
    return result