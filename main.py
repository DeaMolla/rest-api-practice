from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Welcome to my API"}

@app.get("/students")
def get_students():
    return [{"id": 1, "name": "Example"}]


from pydantic import BaseModel

class Student(BaseModel):
    id: int
    name: str

@app.post("/students")
def create_student(student: Student):
    return {"message": "Student received", "student": student}
