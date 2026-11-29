from fastapi import FastAPI

app = FastAPI()

@app.get("/") #endpoint1 #root endpoint
def home():
    return {"message": "Welcome to FastAPI, Arpit"}

@app.get("/about") #endpoint2
def about():
    return {"message": "This is our first FastAPI project, SWAGATAM"}


@app.get("/info") #endpoint3
def info():
    return {"message": "This is a sample route created."}

@app.get("/student")
def get_student():
    return {
        "name": "Ravi",
        "course": "FastAPI",
        "status": "Active"
    }

@app.get("/courses")
def get_courses():
    return {
        "courses": ["Python", "FastAPI", "Data Science"]
    }

@app.get("/message")
def get_message():
    return "This is a simple text response"

@app.get("/student1")
def get_student():
    return {
        "id": 1,
        "name": "Ravi",
        "course": "FastAPI"
    }

@app.get("/students")
def get_students():
    return {
        "students": [
            {"id": 1, "name": "Ravi"},
            {"id": 2, "name": "Anita"},
            {"id": 3, "name": "Kiran"}
        ]
    }

@app.get("/p/{item_id}")
def get_item(item_id: int):
    return {
        "item_id": item_id,
        "message": "Item details returned successfully"
    }

@app.get("/search")
def search_items(keyword: str):
    return {
        "keyword": keyword,
        "message": f"Search result for {keyword}"
    }


@app.__getattribute__("/tasks")
def create_task():
    return {
        "message": "Task created successfully"
    }


from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    genre: Optional[str]
    available: bool

@app.post("/books")
def add_book(book: Book):
    return {
        "message": f"{book.title} Book added successfully with genre {book.genre} and is_available{book.available}."
    }