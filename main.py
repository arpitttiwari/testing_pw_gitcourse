from fastapi import FastAPI
from pydantic import BaseModel

app1 = FastAPI()

class Task(BaseModel):
    title: str
    status: str
    priority: str

@app1.get("/")
def home():
    return {
        "message": "Welcome to the Simple Task API"
    }

@app1.get("/tasks/{task_id}") #path parameter
def get_task(task_id: int):
    return {
        "task_id": task_id,
        "title": f"Task {task_id}",
        "status": "pending"
    }

@app1.get("/tasks")
def get_tasks(status: str = "all"): #query parameter
    return {
        "status_filter": status,
        "message": f"Showing tasks with status: {status}"
    }

@app1.get("/src/path/tasks")
def get_tasks(status: str = "all"): #query parameter
    return {
        "status_filter": status,
        "message": f"Showing tasks with status: {status}"
    }

@app1.post("/tasks")
def create_task(task: Task):
    return {
        "message": "Task created successfully",
        "task": task
    }