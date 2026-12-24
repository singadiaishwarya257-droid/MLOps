from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
    name: str
    age: int
    

# GET request
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


# POST request
@app.get("/about")
def about():
    return {"message": "This is the about page"}

@app.get("/docs")
def docs():
    return {"message": "This is the docs page"}


@app.post('/student')
def Create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student.name,
        "age": student.age
    }

