from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4

app = FastAPI()

class TaskIn(BaseModel):
    title: str
    description: Optional[str] = None
    done: bool = False

class Task(TaskIn):
    id: str

tasks = {}

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task_in: TaskIn):
    task_id = str(uuid4())
    task = Task(id=task_id, **task_in.dict())
    tasks[task_id] = task
    return task

@app.get("/tasks", response_model=List[Task])
def list_tasks():
    return list(tasks.values())

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, task_in: TaskIn):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not all found")
    task = Task(id=task_id, **task_in.dict())
    tasks[task_id] = task
    return task

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
    return
