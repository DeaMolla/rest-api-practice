from fastapi import FastAPI

app = FastAPI()

@app.get("/students")
def get_students():
    return [{"id": 1, "name": "Example"}]