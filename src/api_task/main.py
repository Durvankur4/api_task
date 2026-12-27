from datetime import datetime
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from uuid import uuid4

app = FastAPI()


class TaskUpdate(BaseModel):
    title: str | None = None
    is_done: bool | None = None


class Task(BaseModel):
    id: str
    title: str
    is_done: bool
    created_at: datetime
    updated_at: datetime


TASK: dict[str, Task] = {}


@app.get(path="/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):

    task = TASK.get(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.get(path="/tasks", response_model=list[Task])
def get_all_tasks():

    return list(TASK.values())


@app.post(path="/tasks/", response_model=Task, status_code=201)
def create_task(payload: str):

    task = Task(
        id=str(uuid4()),
        title=payload,
        is_done=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    TASK[task.id] = task

    return task


@app.patch(path="/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, payload: TaskUpdate):

    task = TASK.get(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updated = task.model_copy(
        update={
            "title": payload.title if payload.title is not None else task.title,
            "is_done": payload.is_done if payload.is_done is not None else task.is_done,
            "updated_at": datetime.now()
        }
    )

    TASK[task_id] = updated

    return updated


@app.delete(path="/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):

    if task_id not in TASK:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    del TASK[task_id]