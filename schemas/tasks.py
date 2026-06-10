from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime, timezone



class TaskStatus(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


class Task(BaseModel):
    title: str
    description: str
    status: TaskStatus
    created_at: datetime = Field(default=datetime.now(timezone.utc))
