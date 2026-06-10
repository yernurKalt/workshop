from typing import List

from repositories.task_repo import TaskRepository
from schemas.tasks import Task
from fastapi import HTTPException, status
import uuid


def create_task(task_repo: TaskRepository, task) -> Task:
    id = str(uuid.uuid4())
    return task_repo.create_task(task, task_id=id)

def get_task(task_repo: TaskRepository, task_id: str) -> Task:
    task = task_repo.get_task(task_id=task_id) 
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "such task does not exist"}
        )
    return task

def get_tasks(task_repo: TaskRepository) -> dict[str, Task]| None:
    tasks = task_repo.get_all_tasks()
    return tasks

def delete_task(task_repo: TaskRepository, task_id: str) -> bool:
    result = task_repo.delete_task(task_id=task_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": f"task with id {task_id} does not exist"}
        )
    return True

def update_task(task_repo: TaskRepository, task_id: str, updated_task: Task) -> Task:
    return task_repo.update_task(task_id=task_id, updated_task=updated_task)