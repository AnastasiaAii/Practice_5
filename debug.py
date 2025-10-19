from fastapi import FastAPI, APIRouter
from pydantic import BaseModel

app = FastAPI()
test_router = APIRouter()

class TodoItem(BaseModel):
    item: str

@test_router.put("/todo/{todo_id}")
async def update_todo(todo_data: TodoItem, todo_id: int):
    return {"message": f"Updated {todo_id} with {todo_data.item}"}

app.include_router(test_router)

@app.get("/")
async def root():
    return {"message": "Debug server working"}