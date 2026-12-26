from datetime import datetime
from pydantic import BaseModel
from fastapi import FastAPI
from uuid import uuid4

app = FastAPI()

class Task(BaseModel):
    id : str
    title : str
    is_done : bool
    created_at : datetime
    updated_at : datetime

TASK : dict[str : Task] = {}

@app.get(path ='tasks/{task_id}',response_model = Task)
def get_task(task_id : str):

    task = TASK[task_id]
    if not task:
        raise HTTPException(status_code = 404 ,detail = 'task not found')
    return task 

@app.post(path ='tasks/',response_model = Task, status_code = 201)
def create_task(payload):

    Task = TASK(
        id = str(uuid4()),
        title = payload.task(),
        is_done =  False,
        created_at = datetime.now(),
        updated_at = datetime.now(),
    )
    TASK[Task.id] = Task




# Taskname : str
# Id : uniq
# Is_done : str or bool
# Taskdesc : str 
# Created_at : datetime
# Updated_at : datetime
