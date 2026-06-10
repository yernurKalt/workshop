from schemas.tasks import Task


class TaskRepository:
    def __init__(self, db: dict[str, Task]):
        self.db = db

    def create_task(self, task: Task, task_id: str) -> Task:
        self.db[task_id] = task
        return task

    def get_task(self, task_id: str) -> Task | None:
        task = self.db.get(task_id, None)
        return task

    
    def get_all_tasks(self) -> dict[str, Task] | None:
        return self.db

    def update_task(self, task_id: str, updated_task: Task) -> Task:
        if task_id in self.db:
            self.db[task_id] = updated_task
            return updated_task
        self.db[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: str) -> Task | None:
        task = self.db.pop(task_id, None)
        return task