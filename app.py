from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from db import get_session, Todo, get_all_todos, create_todo, update_todo, delete_todo

app = FastAPI()

@app.get("/")
async def root():
    with get_session() as session:
        todos = get_all_todos(session)
    return {"todos": todos}

@app.get("/todos")
async def list_todos():
    with get_session() as session:
        return get_all_todos(session)

@app.post("/todos")
async def create_todo_item(task: str):
    with get_session() as session:
        create_todo(session, task)
    return {"message": "Todo created"}

@app.put("/todos/{todo_id}")
async def update_todo_item(todo_id: int, task: str):
    with get_session() as session:
        updated = update_todo(session, todo_id, task)
    return {"message": "Todo updated" if updated else "Todo not found"}

@app.delete("/todos/{todo_id}")
async def delete_todo_item(todo_id: int):
    with get_session() as session:
        result = delete_todo(session, todo_id)
    return {"message": "Todo deleted" if result else "Todo not found"}

@app.get("/static/index.html", response_class=HTMLResponse)
async def serve_static():
    import os
    static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
    with open(os.path.join(static_dir, "index.html"), "r") as f:
        return HTMLResponse(content=f.read())
