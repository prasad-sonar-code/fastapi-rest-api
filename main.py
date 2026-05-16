from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import datetime

app = FastAPI(
    title="Prasad's DevOps Task API",
    description="A REST API built with FastAPI — Part of DevOps Portfolio",
    version="1.0.0"
)

# In-memory database
tasks = []
task_id_counter = 1

class Task(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "pending"
    priority: str = "medium"

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    created_at: str

@app.get("/")
def root():
    return {
        "message": "Welcome to Prasad's DevOps Task API",
        "version": "1.0.0",
        "docs": "/docs",
        "github": "github.com/prasad-sonar-code"
    }

@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": str(datetime.datetime.now())}

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: Task):
    global task_id_counter
    new_task = {
        "id": task_id_counter,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "created_at": str(datetime.datetime.now())
    }
    tasks.append(new_task)
    task_id_counter += 1
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    existing = next((t for t in tasks if t["id"] == task_id), None)
    if not existing:
        raise HTTPException(status_code=404, detail="Task not found")
    existing.update({
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority
    })
    return existing

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks = [t for t in tasks if t["id"] != task_id]
    return {"message": f"Task {task_id} deleted successfully"}

@app.get("/tasks/status/{status}")
def get_tasks_by_status(status: str):
    filtered = [t for t in tasks if t["status"] == status]
    return {"status": status, "count": len(filtered), "tasks": filtered}
