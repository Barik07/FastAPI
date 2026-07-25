from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
todos = []

class Todo(BaseModel):
    id:int
    title:str
    complete:bool


#Create Operation
@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return {"msg": "TODO ADDED", "data":todo}


#Read Operation
@app.get("/todos")
def get_todos():
    return todos


#Single Todo
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return{"error":"Todo not found"}


#Update Operation
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, update_todo:Todo):
    for index,todo in enumerate(todos):
        if todo.id ==todo_id:
            todos[index] = update_todo
            return{
                "message":"Data Updated",
                "data":update_todo
            }
    return{"error":"Todo not Found"}


#Delete Operation
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message":"Data Delete"}
    return{"error":"Todo not found"}